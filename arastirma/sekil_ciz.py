"""Çoklu tohum karşılaştırma grafiği (iç test ve APTOS 2019 dış doğrulama).

Çalıştırma (kök dizinden):
    C:/Users/kuyus/venvs/retina/Scripts/python -I arastirma/sekil_ciz.py
"""
import json
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

KOK = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
OUT_DIR = os.path.join(KOK, "arastirma", "sekiller")
OUT_PATH = os.path.join(OUT_DIR, "coklu_seed.png")
VERI = os.path.join(KOK, "retina-ai-v2", "outputs")

METRIKLER = [("qwk", "QWK"), ("macro_f1", "Makro-F1"), ("referable_roc_auc", "Sevk AUC")]
SERILER = ["B0-T42", "B0-T123", "B0-T456"]


def oku(yol):
    with open(yol, encoding="utf-8") as f:
        return json.load(f)


PANELLER = [
    (
        "İç test (n=4.968)",
        [
            oku(os.path.join(VERI, "logs", "metrics.json")),
            oku(os.path.join(VERI, "seeds", "test_123.json")),
            oku(os.path.join(VERI, "seeds", "test_456.json")),
        ],
    ),
    (
        "APTOS 2019 (n=3.662)",
        [
            oku(os.path.join(VERI, "external", "metrics_uyumlu.json")),
            oku(os.path.join(VERI, "seeds", "aptos_123", "metrics.json")),
            oku(os.path.join(VERI, "seeds", "aptos_456", "metrics.json")),
        ],
    ),
]

RENKLER = ["#4C72B0", "#DD8452", "#55A868"]


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    fig, eksenler = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
    x = np.arange(len(METRIKLER))
    genislik = 0.26

    for ax, (baslik, kaynaklar) in zip(eksenler, PANELLER):
        for i, (seri, veri) in enumerate(zip(SERILER, kaynaklar)):
            degerler = [veri[anahtar] for anahtar, _ in METRIKLER]
            konum = x + (i - 1) * genislik
            cubuklar = ax.bar(konum, degerler, genislik, label=seri, color=RENKLER[i])
            for c, d in zip(cubuklar, degerler):
                ax.text(c.get_x() + c.get_width() / 2, d + 0.01,
                        f"{d:.3f}".replace(".", ","),
                        ha="center", va="bottom", fontsize=6.5)
        ax.set_title(baslik)
        ax.set_xticks(x)
        ax.set_xticklabels([etiket for _, etiket in METRIKLER])
        ax.set_ylim(0, 1)
        ax.grid(axis="y", alpha=0.3)
        ax.set_axisbelow(True)

    eksenler[0].set_ylabel("Değer")
    tutamaklar, etiketler = eksenler[0].get_legend_handles_labels()
    fig.legend(tutamaklar, etiketler, loc="upper center", ncol=3,
               bbox_to_anchor=(0.5, 0.0), fontsize=8, frameon=False)
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    fig.savefig(OUT_PATH, dpi=160, bbox_inches="tight")
    plt.close(fig)
    print(f"Kaydedildi: {OUT_PATH}")


if __name__ == "__main__":
    main()
