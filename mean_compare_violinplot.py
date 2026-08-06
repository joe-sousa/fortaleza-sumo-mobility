import xml.etree.ElementTree as ET
import math
import matplotlib.pyplot as plt
import statistics

# parâmetros globais
RANGE = 100
WARMUP = 245
END_ANALYSIS = 1245


def compute_neighbors(file_path):
    tree = ET.parse(file_path)
    root = tree.getroot()

    times = []
    avg_neighbors = []
    ci_neighbors = []

    for timestep in root.findall("timestep"):

        time = float(timestep.get("time"))

        if not (WARMUP <= time <= END_ANALYSIS):
            continue

        vehicles = []
        time_rel = time - WARMUP

        for v in timestep.findall("vehicle"):
            x = float(v.get("x"))
            y = float(v.get("y"))
            vehicles.append((x, y))

        neighbors_count = []

        for i in range(len(vehicles)):
            count = 0
            for j in range(len(vehicles)):
                if i != j:
                    dx = vehicles[i][0] - vehicles[j][0]
                    dy = vehicles[i][1] - vehicles[j][1]
                    dist = math.sqrt(dx*dx + dy*dy)

                    if dist <= RANGE:
                        count += 1

            neighbors_count.append(count)

        if neighbors_count:
            avg = statistics.mean(neighbors_count)
            std = statistics.stdev(neighbors_count) if len(neighbors_count) > 1 else 0
            n = len(neighbors_count)

            ci = 1.96 * (std / math.sqrt(n)) if n > 1 else 0

            avg_neighbors.append(avg)
            ci_neighbors.append(ci)
            times.append(time_rel)

    final_avg = statistics.mean(avg_neighbors)

    upper = [m + ci for m, ci in zip(avg_neighbors, ci_neighbors)]
    lower = [m - ci for m, ci in zip(avg_neighbors, ci_neighbors)]

    return times, avg_neighbors, lower, upper, final_avg

# ===============================
# BASELINE (corredor + bolsão)
# ===============================
base_low  = compute_neighbors("low/input/fcd_low.xml")
base_med  = compute_neighbors("medium/input/fcd_medium_fixed.xml")
base_high = compute_neighbors("high/input/fcd_high.xml")

# ===============================
# APENAS BOLSÃO
# ===============================
box_low  = compute_neighbors("low/input/fcd_low_no_corridor.xml")
box_med  = compute_neighbors("medium/input/fcd_medium-no-corridor-fixed.xml")
box_high = compute_neighbors("high/input/fcd_high_no_corridor.xml")

# ===============================
# APENAS CORREDOR
# ===============================
corr_low  = compute_neighbors("low/input/fcd_low_with_corridor.xml")
corr_med  = compute_neighbors("medium/input/fcd_medium-with-corridor-fixed.xml")
corr_high = compute_neighbors("high/input/fcd_high_with_corridor.xml")

# ===============================
# SEM INFRA
# ===============================
none_low  = compute_neighbors("low/input/fcd_low_no_corridor_boxbike.xml")
none_med  = compute_neighbors("medium/input/fcd_medium-no-corridor-boxbike-fixed.xml")
none_high = compute_neighbors("high/input/fcd_high_no_corridor_boxbike.xml")

print("=== BASELINE ===")
print("LOW:", round(base_low[4],2))
print("MEDIUM:", round(base_med[4],2))
print("HIGH:", round(base_high[4],2))

print("\n=== ONLY BOX ===")
print("LOW:", round(box_low[4],2))
print("MEDIUM:", round(box_med[4],2))
print("HIGH:", round(box_high[4],2))

print("\n=== ONLY CORRIDOR ===")
print("LOW:", round(corr_low[4],2))
print("MEDIUM:", round(corr_med[4],2))
print("HIGH:", round(corr_high[4],2))

print("\n=== NO INFRA ===")
print("LOW:", round(none_low[4],2))
print("MEDIUM:", round(none_med[4],2))
print("HIGH:", round(none_high[4],2))

plt.figure(figsize=(14,6))

data = [
    # LOW
    base_low[1], box_low[1], corr_low[1], none_low[1],

    # MEDIUM
    base_med[1], box_med[1], corr_med[1], none_med[1],

    # HIGH
    base_high[1], box_high[1], corr_high[1], none_high[1]
]

positions = [1,2,3,4, 6,7,8,9, 11,12,13,14]

parts = plt.violinplot(
    data,
    positions=positions,
    widths=0.8,
    showmeans=True,
    showmedians=True,
    showextrema=False
)

# cores repetidas LOW/MEDIUM/HIGH
colors = ['purple','blue','green','red'] * 3


for i, body in enumerate(parts['bodies']):
    body.set_facecolor(colors[i])
    body.set_edgecolor('black')
    body.set_alpha(0.45)

parts['cmeans'].set_color('red')
parts['cmedians'].set_color('black')

plt.xticks(
    [2.5, 7.5, 12.5],
    ['Baixa Densidade', 'Média Densidade', 'Alta Densidade']
)

plt.ylabel("Média do Nº de Vizinhos")
plt.title("Distribuição da Média de Vizinhos por Infraestrutura")

plt.ylim(0,32)
plt.grid(True, axis='y', alpha=0.3)

plt.plot([], [], color='purple', label='Completo')
plt.plot([], [], color='blue', label='Somente Bolsão')
plt.plot([], [], color='green', label='Somente Corredor')
plt.plot([], [], color='red', label='Sem Infraestrutura')

plt.legend(
    loc='upper center',
    bbox_to_anchor=(0.5, -0.13),
    ncol=4,
    frameon=False
)

plt.axvline(5, color='gray', linestyle='--', alpha=0.3)
plt.axvline(10, color='gray', linestyle='--', alpha=0.3)

plt.tight_layout()
plt.show()