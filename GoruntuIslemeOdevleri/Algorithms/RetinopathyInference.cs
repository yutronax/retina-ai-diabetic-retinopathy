using System.Text.Json;
using Microsoft.ML.OnnxRuntime;
using Microsoft.ML.OnnxRuntime.Tensors;
using OpenCvSharp;

namespace GoruntuIslemeOdevleri.Algorithms;

internal sealed record RetinopathyResult(Mat Preprocessed, float[] Probabilities, int Grade) : IDisposable
{
    public void Dispose() => Preprocessed.Dispose();
}

internal sealed class PreprocessConfig
{
    public int ImageSize { get; init; }
    public float[] Mean { get; init; } = [];
    public float[] Std { get; init; } = [];
    public bool Crop { get; init; }
    public string Method { get; init; } = "none";
    public int CropThreshold { get; init; } = 10;
    public double BenGrahamSigma { get; init; } = 10.0;
    public double ClaheClipLimit { get; init; } = 2.0;
    public int ClaheTileGridSize { get; init; } = 8;
    public bool HarmonizeColor { get; init; } = true;
    public int HarmonizeSize { get; init; } = 512;
    public double ColorThreshold { get; init; } = 8.0;

    public static PreprocessConfig Load(string path)
    {
        var options = new JsonSerializerOptions { PropertyNameCaseInsensitive = true, PropertyNamingPolicy = JsonNamingPolicy.SnakeCaseLower };
        PreprocessConfig config = JsonSerializer.Deserialize<PreprocessConfig>(File.ReadAllText(path), options)
            ?? throw new InvalidDataException("preprocess.json okunamadı.");
        if (config.ImageSize <= 0 || config.Mean.Length != 3 || config.Std.Length != 3 || config.Std.Any(x => x == 0))
            throw new InvalidDataException("preprocess.json içindeki image_size, mean veya std geçersiz.");
        if (config.Method is not ("none" or "ben_graham" or "clahe"))
            throw new InvalidDataException("preprocess.method yalnız none, ben_graham veya clahe olabilir.");
        return config;
    }
}

internal static class RetinopathyInference
{
    public static RetinopathyResult Run(string modelPath, string configPath, Mat bgrSource)
    {
        PreprocessConfig config = PreprocessConfig.Load(configPath);
        using Mat rgb = new();
        Cv2.CvtColor(bgrSource, rgb, ColorConversionCodes.BGR2RGB);
        using Mat processed = Preprocess(rgb, config);
        using Mat resized = new();
        Cv2.Resize(processed, resized, new Size(config.ImageSize, config.ImageSize), 0, 0, InterpolationFlags.Linear);

        var tensor = new DenseTensor<float>(new[] { 1, 3, config.ImageSize, config.ImageSize });
        for (int y = 0; y < resized.Rows; y++)
        for (int x = 0; x < resized.Cols; x++)
        {
            Vec3b pixel = resized.At<Vec3b>(y, x);
            tensor[0, 0, y, x] = (pixel.Item0 / 255f - config.Mean[0]) / config.Std[0];
            tensor[0, 1, y, x] = (pixel.Item1 / 255f - config.Mean[1]) / config.Std[1];
            tensor[0, 2, y, x] = (pixel.Item2 / 255f - config.Mean[2]) / config.Std[2];
        }

        using var session = new InferenceSession(modelPath);
        string inputName = session.InputMetadata.ContainsKey("image") ? "image" : session.InputMetadata.Keys.Single();
        using IDisposableReadOnlyCollection<DisposableNamedOnnxValue> outputs =
            session.Run([NamedOnnxValue.CreateFromTensor(inputName, tensor)]);
        DisposableNamedOnnxValue output = outputs.FirstOrDefault(x => x.Name == "probabilities") ?? outputs.First();
        float[] probabilities = output.AsEnumerable<float>().Take(5).ToArray();
        if (probabilities.Length != 5)
            throw new InvalidDataException("ONNX modeli 5 sınıf olasılığı üretmedi.");
        int grade = Array.IndexOf(probabilities, probabilities.Max());

        var display = new Mat();
        Cv2.CvtColor(resized, display, ColorConversionCodes.RGB2BGR);
        return new RetinopathyResult(display, probabilities, grade);
    }

    // src/preprocess.py ile aynı sıra ve OpenCV işlemleri: RGB, crop, yöntem.
    // src/preprocess.py is_color: kanallar arası ortalama mutlak fark.
    private static bool IsColor(Mat rgb, double threshold)
    {
        Mat[] ch = Cv2.Split(rgb);
        try
        {
            using Mat d1 = new(); using Mat d2 = new();
            Cv2.Absdiff(ch[0], ch[1], d1); Cv2.Absdiff(ch[1], ch[2], d2);
            return (Cv2.Mean(d1).Val0 + Cv2.Mean(d2).Val0) / 2.0 > threshold;
        }
        finally { foreach (Mat c in ch) c.Dispose(); }
    }

    // src/preprocess.py harmonize_color: yeşil kanal, kırpma, boyut, CLAHE(2.0, 8x8), 3 kanal.
    private static Mat HarmonizeColor(Mat rgb, int size, int threshold)
    {
        Mat[] ch = Cv2.Split(rgb);
        try
        {
            Mat green = ch[1];
            using Mat mask = new();
            Cv2.Threshold(green, mask, threshold, 255, ThresholdTypes.Binary);
            Rect box = Cv2.BoundingRect(mask);
            using Mat cropped = box.Width > 0 && box.Height > 0 ? new Mat(green, box).Clone() : green.Clone();
            using Mat resized = new();
            Cv2.Resize(cropped, resized, new Size(size, size), 0, 0, InterpolationFlags.Area);
            using CLAHE clahe = Cv2.CreateCLAHE(2.0, new Size(8, 8));
            using Mat enhanced = new();
            clahe.Apply(resized, enhanced);
            Mat result = new();
            Cv2.Merge([enhanced, enhanced, enhanced], result);
            return result;
        }
        finally { foreach (Mat c in ch) c.Dispose(); }
    }

    private static Mat Preprocess(Mat rgb, PreprocessConfig config)
    {
        Mat current = config.HarmonizeColor && IsColor(rgb, config.ColorThreshold)
            ? HarmonizeColor(rgb, config.HarmonizeSize, config.CropThreshold)
            : rgb.Clone();
        if (config.Crop)
        {
            using Mat gray = new();
            using Mat mask = new();
            Cv2.CvtColor(current, gray, ColorConversionCodes.RGB2GRAY);
            Cv2.Threshold(gray, mask, config.CropThreshold, 255, ThresholdTypes.Binary);
            Cv2.FindContours(mask, out Point[][] contours, out _, RetrievalModes.External, ContourApproximationModes.ApproxSimple);
            if (contours.Length > 0)
            {
                Rect bounds = Cv2.BoundingRect(contours.MaxBy(contour => Cv2.ContourArea(contour))!);
                Mat cropped = new Mat(current, bounds).Clone();
                current.Dispose();
                current = cropped;
            }
        }

        if (config.Method == "ben_graham")
        {
            using Mat blurred = new();
            Mat corrected = new();
            double sigma = Math.Max(config.BenGrahamSigma, 0.1);
            Cv2.GaussianBlur(current, blurred, new Size(0, 0), sigma, sigma);
            Cv2.AddWeighted(current, 4.0, blurred, -4.0, 128.0, corrected);
            current.Dispose();
            current = corrected;
        }
        else if (config.Method == "clahe")
        {
            using Mat lab = new();
            Cv2.CvtColor(current, lab, ColorConversionCodes.RGB2Lab);
            Mat[] channels = Cv2.Split(lab);
            using CLAHE clahe = Cv2.CreateCLAHE(config.ClaheClipLimit,
                new Size(config.ClaheTileGridSize, config.ClaheTileGridSize));
            using Mat enhancedLightness = new();
            clahe.Apply(channels[0], enhancedLightness);
            channels[0].Dispose();
            channels[0] = enhancedLightness.Clone();
            using Mat enhancedLab = new();
            Cv2.Merge(channels, enhancedLab);
            foreach (Mat channel in channels) channel.Dispose();
            Mat enhanced = new();
            Cv2.CvtColor(enhancedLab, enhanced, ColorConversionCodes.Lab2RGB);
            current.Dispose();
            current = enhanced;
        }
        return current;
    }
}
