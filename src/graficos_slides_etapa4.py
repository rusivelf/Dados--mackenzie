"""Gera os três gráficos usados nos slides 5, 6 e 7 do vídeo da Etapa 4."""
import pandas as pd, numpy as np, seaborn as sns, matplotlib.pyplot as plt, sys
# Gráficos dos slides do vídeo final (Etapa 4). Rode dentro da pasta src/.
entrada = sys.argv[1] if len(sys.argv) > 1 else "../data/unip_tic_variaveis_selecionadas.csv"
out = sys.argv[2] if len(sys.argv) > 2 else "."
df = pd.read_csv(entrada, sep=";")
base = df[df.TP_DIMENSAO.isin([1, 2])].copy()
base["MOD"] = base.TP_MODALIDADE_ENSINO.map({1: "Presencial", 2: "EAD"})
NAVY, ORANGE = "#2a4e6e", "#d98e44"
cores = {"EAD": NAVY, "Presencial": ORANGE}
sns.set_theme(style="whitegrid", font_scale=1.25)
def salvar(fig, nome):
    sns.despine(fig=fig); fig.tight_layout(); fig.savefig(f"{out}/{nome}.png", dpi=200); plt.close(fig)

# slide 5: ofertas x matrículas
of = base.MOD.value_counts(normalize=True) * 100
mt = base.groupby("MOD").QT_MAT.sum(); mt = mt / mt.sum() * 100
d = pd.DataFrame({"% das ofertas": of, "% das matrículas": mt}).T.reset_index().melt(id_vars="index", var_name="MOD", value_name="v")
fig, ax = plt.subplots(figsize=(7.5, 3.9))
sns.barplot(d, x="index", y="v", hue="MOD", hue_order=["EAD", "Presencial"], palette=cores, saturation=1, ax=ax)
for c in ax.containers: ax.bar_label(c, fmt="%.0f%%", fontsize=12, fontweight="bold")
ax.set(xlabel="", ylabel="Percentual do total", ylim=(0, 108)); ax.legend(title="")
salvar(fig, "slide5_ofertas_matriculas")

# slide 6: concentração
ead = base[base.MOD == "EAD"].QT_MAT.sort_values(ascending=False).to_numpy()
acum = ead.cumsum() / ead.sum() * 100
x = np.arange(1, len(ead) + 1) / len(ead) * 100
metade = int(np.argmax(acum >= 50)) + 1
fig, ax = plt.subplots(figsize=(7.5, 3.9))
ax.plot(x, acum, color=NAVY, lw=2.5)
ax.axhline(50, ls="--", color="gray", lw=1)
ax.scatter([x[metade - 1]], [acum[metade - 1]], color=ORANGE, s=80, zorder=3)
ax.annotate(f"{metade} ofertas reúnem\nmetade das matrículas", xy=(x[metade - 1], 50), xytext=(20, 32), fontsize=13)
ax.set(xlabel="% das ofertas EAD (da maior para a menor)", ylabel="% acumulado das matrículas")
salvar(fig, "slide6_concentracao")

# slide 7: regiões
r = base.groupby(["NO_REGIAO", "MOD"]).QT_MAT.sum().reset_index()
ordem = r.groupby("NO_REGIAO").QT_MAT.sum().sort_values(ascending=False).index
fig, ax = plt.subplots(figsize=(7.5, 3.9))
sns.barplot(r, x="NO_REGIAO", y="QT_MAT", hue="MOD", hue_order=["EAD", "Presencial"], order=ordem, palette=cores, saturation=1, ax=ax)
ax.set(xlabel="", ylabel="Matrículas"); ax.legend(title="")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, p: f"{v:,.0f}".replace(",", ".")))
salvar(fig, "slide7_regioes")
print("metade:", metade)
