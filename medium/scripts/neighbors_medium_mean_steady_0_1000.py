import xml.etree.ElementTree as ET
import math
import matplotlib.pyplot as plt
import statistics

# parâmetros
RANGE = 100           # raio de comunicação em metros
WARMUP = 200
END_ANALYSIS = 1200

tree = ET.parse("../input/fcd_medium.xml")
root = tree.getroot()

times = []
avg_neighbors = []
std_neighbors = []

for timestep in root.findall("timestep"):

    time = float(timestep.get("time"))

    if time < WARMUP or time > END_ANALYSIS:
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

        avg_neighbors.append(avg)
        std_neighbors.append(std)
        times.append(time_rel)

# média final
final_avg = statistics.mean(avg_neighbors)
print("Average neighbors (steady state):", round(final_avg,2))

# limites da máscara
upper = [m + s for m, s in zip(avg_neighbors, std_neighbors)]
lower = [m - s for m, s in zip(avg_neighbors, std_neighbors)]

# gráfico
plt.figure(figsize=(8,5))

plt.plot(times, avg_neighbors, color='blue', label="Média")
plt.fill_between(times, lower, upper, color='blue', alpha=0.2,
                 label="Variação (± std)")

plt.xlabel("Tempo (s)")
plt.ylabel("Média do Número de Vizinhos")
plt.title("Média dos Vizinhos - Fortaleza Cenário de Média Densidade")

plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()