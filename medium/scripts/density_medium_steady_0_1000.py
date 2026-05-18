import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt
import statistics

# MESMO recorte da média de vizinhos
WARMUP = 200
END_ANALYSIS = 1200

tree = ET.parse("../input/summary_medium.xml")
root = tree.getroot()

times = []
running = []

for step in root.findall("step"):
    time = float(step.get("time"))

    if time < WARMUP or time > END_ANALYSIS:
        continue
    
    time_rel = time - WARMUP

    times.append(time_rel)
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
plt.plot(times, running, linewidth=2.5)

plt.xlabel("Tempo (s)", fontsize=14)
plt.ylabel("Veículos em Circulação", fontsize=14)
plt.title("Veículos presentes no Cenário de Média Densidade", fontsize=14)
plt.grid(True)

plt.show()