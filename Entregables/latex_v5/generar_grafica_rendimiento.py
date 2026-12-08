from pathlib import Path
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).parent
SOURCE = ROOT.parent.parent / "Implementacion" / "evidencia" / "latencia_entrega_integrada.json"
DATA = json.loads(SOURCE.read_text(encoding="utf-8"))["metrics"]
labels = ["Media", "p50", "p95", "M\u00e1ximo"]
keys = ["mean_ms", "p50_ms", "p95_ms", "max_ms"]
values = [DATA[key] for key in keys]

fig, ax = plt.subplots(figsize=(7.4, 3.8), layout="constrained")
colors = ["#5b6573", "#34495e", "#243b53", "#111111"]
bars = ax.bar(labels, values, color=colors, width=.58)
ax.set_ylabel("Latencia (ms)")
ax.set_title("Latencia de la entrega integrada")
ax.set_ylim(0, max(values) * 1.22)
ax.yaxis.grid(True, color="#d9d9d9", linewidth=.6)
ax.set_axisbelow(True)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
for bar, value in zip(bars, values):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + max(values) * .025,
            f"{value:.2f}", ha="center", va="bottom", fontsize=9)
fig.savefig(ROOT / "figuras" / "grafica_latencia_integrada.png", dpi=300, facecolor="white")
