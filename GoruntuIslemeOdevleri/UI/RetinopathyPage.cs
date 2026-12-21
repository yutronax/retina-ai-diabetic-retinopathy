using System.Diagnostics;
using GoruntuIslemeOdevleri.Algorithms;
using GoruntuIslemeOdevleri.Core;
using OpenCvSharp;

namespace GoruntuIslemeOdevleri.UI;

internal sealed class RetinopathyPage : PageBase
{
    private static readonly string[] GradeNames = ["DR yok", "Hafif DR", "Orta DR", "Şiddetli DR", "Proliferatif DR"];
    private readonly string _modelPath = Path.Combine(AppContext.BaseDirectory, "model", "model.onnx");
    private readonly string _configPath = Path.Combine(AppContext.BaseDirectory, "model", "preprocess.json");
    private readonly ToolStripButton _analyzeButton;
    private readonly ToolStripButton _heatmapButton;
    private readonly ToolStripTextBox _pythonBox;
    private readonly ProbabilityBars _bars;
    private readonly Label _grade;
    private readonly Label _referable;
    private Mat _source = new();
    private string? _sourcePath;

    public RetinopathyPage() : base("Orijinal fundus", "Ön işlenmiş görüntü / ısı haritası")
    {
        AddButton("Fundus Görüntüsü Aç", (_, _) => LoadImage());
        _analyzeButton = AddButton("Derecele", async (_, _) => await AnalyzeAsync(), true);
        _heatmapButton = AddButton("Isı Haritası", async (_, _) => await GenerateHeatmapAsync());
        AddLabel("Python");
        _pythonBox = new ToolStripTextBox { Text = "python", Width = 120, BackColor = Theme.Surface, ForeColor = Theme.Ink };
        _pythonBox.TextChanged += (_, _) => RefreshAvailability();
        Toolbar.Items.Add(_pythonBox);
        var choosePython = new ToolStripButton("Seç…") { ForeColor = Theme.Ink };
        choosePython.Click += (_, _) => ChoosePython();
        Toolbar.Items.Add(choosePython);

        _grade = new Label { Dock = DockStyle.Top, Height = 34, Font = new Font("Segoe UI", 14f, FontStyle.Bold), ForeColor = Theme.Ink };
        _referable = new Label { Dock = DockStyle.Top, Height = 25, Font = Theme.UiBold, ForeColor = Theme.Muted };
        _bars = new ProbabilityBars { Dock = DockStyle.Top };
        var warning = new Label
        {
            Dock = DockStyle.Bottom, Height = 28, Text = "Araştırma/eğitim amaçlıdır, klinik tanı aracı değildir.",
            TextAlign = ContentAlignment.MiddleCenter, BackColor = Theme.TipBack, ForeColor = Theme.Amber, Font = Theme.UiBold
        };
        var resultHost = Results.Parent!;
        Results.Visible = false;
        resultHost.Controls.Add(_bars);
        resultHost.Controls.Add(_referable);
        resultHost.Controls.Add(_grade);
        Controls.Add(warning);
        warning.BringToFront();
        RefreshAvailability();
    }

    private void RefreshAvailability()
    {
        bool modelReady = File.Exists(_modelPath) && File.Exists(_configPath);
        _analyzeButton.Enabled = modelReady;
        string? checkpoint = FindCheckpoint();
        string? projectRoot = FindProjectRoot();
        bool pythonReady = PythonExists(_pythonBox.Text);
        _heatmapButton.Enabled = pythonReady && checkpoint is not null && projectRoot is not null;
        if (!modelReady)
            SetStatus("Model dosyaları bulunamadı. Uygulamanın model klasörüne model.onnx ve preprocess.json koyun.", true);
        else if (!_heatmapButton.Enabled)
            _heatmapButton.ToolTipText = "Isı haritası için Python yolu, src/gradcam.py ve model altında .pt/.pth checkpoint gerekir.";
    }

    private void LoadImage()
    {
        string path = PickImage(this, "Fundus görüntüsü seç");
        if (string.IsNullOrWhiteSpace(path)) return;
        try
        {
            _source.Dispose();
            _source = ImageHelpers.LoadColor(path);
            _sourcePath = path;
            InputView.SetMat(_source);
            OutputView.SetTitle("Ön işlenmiş görüntü");
            SetStatus("Görüntü yüklendi. Dereceleme için “Derecele” düğmesine basın.");
            RefreshAvailability();
        }
        catch (Exception ex) { ShowError(ex); }
    }

    private async Task AnalyzeAsync()
    {
        if (_source.Empty()) { SetStatus("Önce bir fundus görüntüsü seçin.", true); return; }
        try
        {
            SetBusy(true, "Model çalıştırılıyor…");
            using Mat sourceSnapshot = _source.Clone();
            RetinopathyResult result = await Task.Run(() => RetinopathyInference.Run(_modelPath, _configPath, sourceSnapshot));
            using (result)
            {
                OutputView.SetTitle("Ön işlenmiş görüntü");
                OutputView.SetMat(result.Preprocessed);
                _grade.Font = new Font("Segoe UI", 14f, FontStyle.Bold);
                _grade.ForeColor = Theme.Ink;
                _grade.Text = $"Derece {result.Grade} — {GradeNames[result.Grade]}";
                bool referable = result.Grade >= 2;
                _referable.Text = referable ? "● Sevk edilebilir DR (≥2): EVET" : "● Sevk edilebilir DR (≥2): HAYIR";
                _referable.ForeColor = referable ? Theme.Danger : Theme.Accent;
                _bars.SetValues(result.Probabilities);
                AppStatus.Report($"Tahmin: derece {result.Grade} · {GradeNames[result.Grade]}");
            }
        }
        catch (Exception ex) { ShowError(ex); }
        finally { SetBusy(false); }
    }

    private async Task GenerateHeatmapAsync()
    {
        if (_sourcePath is null) { SetStatus("Önce bir fundus görüntüsü seçin.", true); return; }
        string? checkpoint = FindCheckpoint(), projectRoot = FindProjectRoot();
        if (checkpoint is null || projectRoot is null) { RefreshAvailability(); return; }
        string output = Path.Combine(Path.GetTempPath(), $"retina-gradcam-{Guid.NewGuid():N}.png");
        try
        {
            SetBusy(true, "Grad-CAM hazırlanıyor…");
            var start = new ProcessStartInfo
            {
                FileName = _pythonBox.Text.Trim(), WorkingDirectory = projectRoot,
                UseShellExecute = false, RedirectStandardOutput = true, RedirectStandardError = true,
                CreateNoWindow = true
            };
            start.ArgumentList.Add("-m"); start.ArgumentList.Add("src.gradcam");
            start.ArgumentList.Add("--image"); start.ArgumentList.Add(_sourcePath);
            start.ArgumentList.Add("--checkpoint"); start.ArgumentList.Add(checkpoint);
            start.ArgumentList.Add("--out"); start.ArgumentList.Add(output);
            using Process process = Process.Start(start) ?? throw new InvalidOperationException("Python başlatılamadı.");
            string stderr = await process.StandardError.ReadToEndAsync();
            await process.WaitForExitAsync();
            if (process.ExitCode != 0 || !File.Exists(output))
                throw new InvalidOperationException("Grad-CAM üretilemedi." + (string.IsNullOrWhiteSpace(stderr) ? "" : "\r\n" + stderr.Trim()));
            using Mat heatmap = ImageHelpers.LoadColor(output);
            OutputView.SetTitle("Grad-CAM ısı haritası");
            OutputView.SetMat(heatmap);
            AppStatus.Report("Grad-CAM ısı haritası hazır");
        }
        catch (Exception ex) { ShowError(ex); }
        finally
        {
            SetBusy(false);
            try { if (File.Exists(output)) File.Delete(output); } catch { }
        }
    }

    private void ChoosePython()
    {
        using var dialog = new OpenFileDialog { Title = "Python yürütücüsünü seç", Filter = "Python|python.exe;pythonw.exe|Tüm dosyalar|*.*" };
        if (dialog.ShowDialog(this) == DialogResult.OK) _pythonBox.Text = dialog.FileName;
    }

    private string? FindCheckpoint()
    {
        string folder = Path.Combine(AppContext.BaseDirectory, "model");
        return Directory.Exists(folder) ? Directory.EnumerateFiles(folder).FirstOrDefault(p => Path.GetExtension(p) is ".pt" or ".pth") : null;
    }

    private static string? FindProjectRoot()
    {
        DirectoryInfo? directory = new(AppContext.BaseDirectory);
        while (directory is not null)
        {
            if (File.Exists(Path.Combine(directory.FullName, "src", "gradcam.py"))) return directory.FullName;
            directory = directory.Parent;
        }
        return null;
    }

    private static bool PythonExists(string command)
    {
        command = command.Trim().Trim('"');
        if (string.IsNullOrWhiteSpace(command)) return false;
        if (Path.IsPathRooted(command) || command.Contains(Path.DirectorySeparatorChar)) return File.Exists(command);
        string[] extensions = Path.HasExtension(command) ? [""] : ["", ".exe"];
        return (Environment.GetEnvironmentVariable("PATH") ?? "").Split(Path.PathSeparator,
                StringSplitOptions.RemoveEmptyEntries | StringSplitOptions.TrimEntries)
            .Any(folder => extensions.Any(extension => File.Exists(Path.Combine(folder, command + extension))));
    }

    private void SetBusy(bool busy, string? message = null)
    {
        _analyzeButton.Enabled = !busy && File.Exists(_modelPath) && File.Exists(_configPath);
        _heatmapButton.Enabled = !busy && FindCheckpoint() is not null && FindProjectRoot() is not null;
        UseWaitCursor = busy;
        if (message is not null) SetStatus(message);
    }

    private void SetStatus(string text, bool error = false)
    {
        _grade.Text = text;
        _grade.Font = Theme.UiBold;
        _grade.ForeColor = error ? Theme.Amber : Theme.Ink;
        _referable.Text = "";
        _bars.SetValues([]);
        AppStatus.Report(text);
    }

    protected override void Dispose(bool disposing)
    {
        if (disposing) _source.Dispose();
        base.Dispose(disposing);
    }
}
