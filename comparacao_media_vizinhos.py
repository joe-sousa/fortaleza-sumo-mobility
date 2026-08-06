import xml.etree.ElementTree as ET
import math
import matplotlib.pyplot as plt
import statistics

# ==========================================
# PARÂMETROS GLOBAIS
# ==========================================
RANGE = 100
WARMUP = 245
END_ANALYSIS = 1245

# ==========================================
# FUNÇÃO PARA CALCULAR MÉDIA + IC
# ==========================================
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

        # posições dos veículos
        for v in timestep.findall("vehicle"):

            x = float(v.get("x"))
            y = float(v.get("y"))

            vehicles.append((x, y))

        neighbors_count = []

        # cálculo de vizinhos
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

        # média + IC
        if neighbors_count:

            avg = statistics.mean(neighbors_count)

            std = (
                statistics.stdev(neighbors_count)
                if len(neighbors_count) > 1 else 0
            )

            n = len(neighbors_count)

            ci = (
                1.96 * (std / math.sqrt(n))
                if n > 1 else 0
            )

            avg_neighbors.append(avg)
            ci_neighbors.append(ci)
            times.append(time_rel)

    final_avg = statistics.mean(avg_neighbors)

    upper = [
        m + ci
        for m, ci in zip(avg_neighbors, ci_neighbors)
    ]

    lower = [
        m - ci
        for m, ci in zip(avg_neighbors, ci_neighbors)
    ]

    return times, avg_neighbors, lower, upper, final_avg


# ==========================================
# CENÁRIOS
# ==========================================

# LOW
low = compute_neighbors(
    "low/input/fcd_low_with_corridor.xml"
)

# MEDIUM
medium = compute_neighbors(
    "medium/input/fcd_medium-with-corridor-fixed.xml"
)

# HIGH
high = compute_neighbors(
    "high/input/fcd_high_with_corridor.xml"
)

# ==========================================
# MÉDIAS FINAIS
# ==========================================
print("===== MÉDIA FINAL DE VIZINHOS =====")

print("LOW:", round(low[4], 2))
print("MEDIUM:", round(medium[4], 2))
print("HIGH:", round(high[4], 2))

# ==========================================
# GRÁFICO
# ==========================================
plt.figure(figsize=(10,6))

# LOW
plt.plot(
    low[0],
    low[1],
    color='blue',
    linewidth=2,
    label='Baixa Densidade'
)

plt.fill_between(
    low[0],
    low[2],
    low[3],
    color='blue',
    alpha=0.15
)

# MEDIUM
plt.plot(
    medium[0],
    medium[1],
    color='orange',
    linewidth=2,
    label='Média Densidade'
)

plt.fill_between(
    medium[0],
    medium[2],
    medium[3],
    color='orange',
    alpha=0.15
)

# HIGH
plt.plot(
    high[0],
    high[1],
    color='green',
    linewidth=2,
    label='Alta Densidade'
)

plt.fill_between(
    high[0],
    high[2],
    high[3],
    color='green',
    alpha=0.15
)

# ==========================================
# CONFIGURAÇÕES
# ==========================================
plt.xlabel("Tempo (s)", fontsize=12)

plt.ylabel(
    "Média do Nº de Vizinhos",
    fontsize=12
)

plt.title(
    "Distribuição da média de vizinhos em cenário apenas com corredores",
    fontsize=13
)

plt.legend(
    fontsize=11,
    loc='upper center',
    bbox_to_anchor=(0.5, -0.13),
    ncol=3
)

plt.grid(True, alpha=0.3)

plt.subplots_adjust(bottom=0.22)

plt.show()
