import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt
import statistics

# MESMO recorte da média de vizinhos
WARMUP = 0
END_ANALYSIS = 1000

tree = ET.parse("summary_high_v2.xml")
root = tree.getroot()

times = []
running = []

for step in root.findall("step"):
    time = float(step.get("time"))

    if time < WARMUP or time > END_ANALYSIS:
        continue

    times.append(time)
    running.append(int(step.get("running")))

# cálculos estatísticos
mean_running = statistics.mean(running)
median_running = statistics.median(running)
max_running = max(running)

print("===== Scenario statistics (LOW) =====")
print("Mean vehicles running:", round(mean_running,2))
print("Median vehicles running:", median_running)
print("Max vehicles running:", max_running)

# gráfico
plt.figure(figsize=(8,5))
plt.plot(times, running)

plt.xlabel("Tempo (s)")
plt.ylabel("Veículos  Circulando")
plt.title("Veículos presentes no  Cenário de Alta Densidade")
plt.grid(True)

plt.show()