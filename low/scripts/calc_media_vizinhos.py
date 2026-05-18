import xml.etree.ElementTree as ET
import math

# parâmetros
RANGE = 100
WARMUP = 300
END_ANALYSIS = 1800

tree = ET.parse("fcd_low.xml")
root = tree.getroot()

avg_neighbors = []

for timestep in root.findall("timestep"):

    time = float(timestep.get("time"))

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

# média final
final_avg = sum(avg_neighbors) / len(avg_neighbors)

print("Average neighbors (steady state):", round(final_avg, 3))