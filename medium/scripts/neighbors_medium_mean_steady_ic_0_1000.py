import xml.etree.ElementTree as ET
import math
import matplotlib.pyplot as plt
import statistics

# parâmetros
RANGE = 100           # raio de comunicação em metros
WARMUP = 245
END_ANALYSIS = 1245

# carregar arquivo
tree = ET.parse("../input/fcd_medium_fixed.xml")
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

    # coletar posições dos veículos
    for v in timestep.findall("vehicle"):
        x = float(v.get("x"))
        y = float(v.get("y"))
        vehicles.append((x, y))

    neighbors_count = []

    # calcular vizinhos por veículo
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

    # calcular média + IC
    if neighbors_count:
        avg = statistics.mean(neighbors_count)
        std = statistics.stdev(neighbors_count) if len(neighbors_count) > 1 else 0
        n = len(neighbors_count)

        # intervalo de confiança 95%
        ci = 1.96 * (std / math.sqrt(n)) if n > 1 else 0

        avg_neighbors.append(avg)
        ci_neighbors.append(ci)
        times.append(time_rel)

# média final (steady state)
final_avg = statistics.mean(avg_neighbors)
print("Average neighbors (steady state):", round(final_avg, 2))

# limites do intervalo de confiança
upper = [m + ci for m, ci in zip(avg_neighbors, ci_neighbors)]
lower = [m - ci for m, ci in zip(avg_neighbors, ci_neighbors)]

# gráfico
plt.figure(figsize=(8,5))

plt.plot(times, avg_neighbors, color='blue', linewidth=2.5, label="Média")
plt.fill_between(times, lower, upper, color='blue', alpha=0.2,
                 label="IC 95%")

plt.xlabel("Tempo (s)", fontsize=12)
plt.ylabel("Média do Número de Vizinhos", fontsize=12)
plt.title("Média dos Vizinhos - Fortaleza (Média Densidade)", fontsize=13)

plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()