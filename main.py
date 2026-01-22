from odf.opendocument import load
from odf.table import Table, TableRow, TableCell
from odf.text import P
import numpy as np
import matplotlib.pyplot as plt


# Carregar arquivo
doc = load("Ficha Bryan Mbeumo.ods")
table = doc.spreadsheet.getElementsByType(Table)[0]

stats = {}

for row in table.getElementsByType(TableRow):
    cells = row.getElementsByType(TableCell)
    
    if len(cells) >= 3:
        name = ""
        value = ""
        
        # Nome da stat
        ps_name = cells[0].getElementsByType(P)
        if ps_name and ps_name[0].firstChild:
            name = ps_name[0].firstChild.data.strip()
        
        # Valor da stat
        ps_value = cells[2].getElementsByType(P)
        if ps_value and ps_value[0].firstChild:
            value = ps_value[0].firstChild.data.strip()
        
        # Filtrar linhas válidas
        if name and value.isdigit():
            stats[name] = int(value)

stats

radar_stats = {
    "DRI": (stats["Ball Control"] + stats["Dribbling"] + stats["Tight Possession"] + stats["Balance"]) / 4,
    "PAS": (stats["Low Pass"] + stats["Lofted Pass"] + stats["Place Kicking"] + stats["Curl"]) / 4,
    "SHO": (stats["Finishing"] + stats["Place Kicking"] + stats["Offensive Awareness"]) / 3,
    "VEL": (stats["Speed"] + stats["Acceleration"]) / 2,
    "DEF": (stats["Defensive Awareness"] + stats["Tackling"] + stats["Aggression"] + stats["Defensive Engagement"] + + stats["Heading"]) / 5,
    "FIS": (stats["Physical Contact"] + stats["Stamina"] + stats["Jump"]) / 3
}

labels = list(radar_stats.keys())
values = list(radar_stats.values())

values += values[:1]
angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
angles += angles[:1]

fig, ax = plt.subplots(figsize=(5, 5), subplot_kw=dict(polar=True))

# Estilo eFootball
ax.set_ylim(0, 100)
ax.grid(True, alpha = 0.3)
ax.set_yticklabels([])

ax.set_theta_offset(np.pi / 2)
ax.set_theta_direction(-1)
ax.set_thetagrids(np.degrees(angles[:-1]), labels, color="black")

ax.plot(angles, values, linewidth=2)
ax.fill(angles, values, alpha=0.35)

# Mostrar valor médio em cada vértice

for angle, value in zip(angles[:-1], values[:-1]):
    offset = 6 if value < 90 else 1
    ax.text(
        angle,
        value + 6,              # deslocamento para fora do polígono
        f"{value:.0f}",         # valor arredondado
        ha="center",
        va="center",
        fontsize=9,
        fontweight="bold",
        color="#111111"
    )


ax.set_title("Ficha Bryan Mbeumo – Radar Stats", color="black", pad=20)

plt.savefig("Bryan Mbuemo.png", dpi=300, bbox_inches="tight")
plt.show()
