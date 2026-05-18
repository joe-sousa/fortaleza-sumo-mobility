import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt

tree = ET.parse("summary_low.xml")
root = tree.getroot()

times = []
running = []

for step in root.findall("step"):
    times.append(float(step.get("time")))
    running.append(int(step.get("running")))

plt.figure(figsize=(8,5))
plt.plot(times, running)

plt.xlabel("Time (s)")
plt.ylabel("Vehicles running")
plt.title("Vehicles present in scenario - Fortaleza Low")
plt.grid(True)

plt.show()