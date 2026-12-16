namespace GoruntuIslemeOdevleri.UI;

internal sealed class ProbabilityBars : Control
{
    private static readonly string[] Names = ["0 · DR yok", "1 · Hafif", "2 · Orta", "3 · Şiddetli", "4 · Proliferatif"];
    private float[] _values = new float[5];

    public ProbabilityBars()
    {
        DoubleBuffered = true;
        BackColor = Theme.Window;
        ForeColor = Theme.Ink;
        Height = 118;
    }

    public void SetValues(float[] values)
    {
        _values = values.Length == 5 ? values.ToArray() : new float[5];
        Invalidate();
    }

    protected override void OnPaint(PaintEventArgs e)
    {
        base.OnPaint(e);
        int labelWidth = Math.Min(145, Width / 3), valueWidth = 58;
        int barWidth = Math.Max(10, Width - labelWidth - valueWidth - 18);
        using var labelFont = new Font("Segoe UI", 8.5f);
        using var valueFont = new Font("Segoe UI", 8.5f, FontStyle.Bold);
        using var track = new SolidBrush(Theme.Surface);
        using var fill = new SolidBrush(Theme.Accent);
        for (int i = 0; i < 5; i++)
        {
            int y = 5 + i * 22;
            TextRenderer.DrawText(e.Graphics, Names[i], labelFont, new Rectangle(4, y, labelWidth, 18), Theme.Muted,
                TextFormatFlags.VerticalCenter | TextFormatFlags.EndEllipsis);
            var bar = new Rectangle(labelWidth + 8, y + 3, barWidth, 12);
            e.Graphics.FillRectangle(track, bar);
            e.Graphics.FillRectangle(fill, bar.X, bar.Y, (int)Math.Round(bar.Width * Math.Clamp(_values[i], 0, 1)), bar.Height);
            TextRenderer.DrawText(e.Graphics, $"%{_values[i] * 100:0.0}", valueFont,
                new Rectangle(bar.Right + 5, y, valueWidth, 18), Theme.Ink, TextFormatFlags.VerticalCenter);
        }
    }
}
