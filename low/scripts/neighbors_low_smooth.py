import xml.etree.ElementTree as ET
import math
import matplotlib.pyplot as plt
import numpy as np

# parâmetros
RANGE = 100           # raio de comunicação em metros
WARMUP = 300          # remover início
END_ANALYSIS = 1800   # remover final
WINDOW = 20           # janela de suavização

# carregar arquivo FCD
tree = ET.parse("fcd_low.xml")
root = tree.getroot()

times = []
avg_neighbors = []
std_neighbors = []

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

        avg = np.mean(neighbors_count)
        std = np.std(neighbors_count)

        avg_neighbors.append(avg)
        std_neighbors.append(std)
        times.append(time)

# média final
final_avg = np.mean(avg_neighbors)
print("Average neighbors (steady state):", round(final_avg, 2))

# converter para arrays
avg_neighbors = np.array(avg_neighbors)
std_neighbors = np.array(std_neighbors)
times = np.array(times)

# função de média móvel
def moving_average(data, window):
    return np.convolve(data, np.ones(window)/window, mode='valid')

# suavizar dados
avg_smooth = moving_average(avg_neighbors, WINDOW)
std_smooth = moving_average(std_neighbors, WINDOW)
times_smooth = times[:len(avg_smooth)]

# plotar gráfico
plt.figure(figsize=(8,5))

plt.plot(
    times_smooth,
    avg_smooth,
    color='blue',
    linewidth=2,
    label='Average neighbors'
)

plt.fill_between(
    times_smooth,
    avg_smooth - std_smooth,
    avg_smooth + std_smooth,
    color='blue',
    alpha=0.2,
    label='Variation (± std)'
)

plt.xlabel("Time (s)")
plt.ylabel("Average number of neighbors")
plt.title("Average Neighbors - Fortaleza Low Scenario (100m)")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()