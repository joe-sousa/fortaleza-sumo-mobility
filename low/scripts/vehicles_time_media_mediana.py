import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt
import statistics

tree = ET.parse("summary_low.xml")
root = tree.getroot()

times = []
running = []

for step in root.findall("step"):
    times.append(float(step.get("time")))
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

plt.xlabel("Time (s)")
plt.ylabel("Vehicles running")
plt.title("Vehicles present in scenario - Fortaleza Low")
plt.grid(True)

plt.show()