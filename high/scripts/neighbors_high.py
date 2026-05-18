import xml.etree.ElementTree as ET
import math
import matplotlib.pyplot as plt

# parâmetros
RANGE = 50          # raio de comunicação em metros
WARMUP = 500          # remover início
END_ANALYSIS = 7500   # remover final

# carregar arquivo FCD
tree = ET.parse("fcd_high.xml")
root = tree.getroot()

times = []
avg_neighbors = []

for timestep in root.findall("timestep"):

    time = float(timestep.get("time"))

    # filtrar intervalo estável
    if time < WARMUP or time > END_ANALYSIS:
        continue

    vehicles = []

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
        avg = sum(neighbors_count) / len(neighbors_count)
        avg_neighbors.append(avg)
        times.append(time)

# calcular média final
final_avg = sum(avg_neighbors) / len(avg_neighbors)

print("Average neighbors (steady state):", round(final_avg, 2))

# plotar gráfico
plt.figure(figsize=(8,5))
plt.plot(times, avg_neighbors, color='blue')
plt.xlabel("Time (s)")
plt.ylabel("Average number of neighbors")
plt.title("Average Neighbors - Fortaleza High Scenario (100m)")
plt.grid(True)

plt.tight_layout()
plt.show()