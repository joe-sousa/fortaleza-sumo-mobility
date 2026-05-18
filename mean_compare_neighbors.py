import xml.etree.ElementTree as ET
import math
import matplotlib.pyplot as plt

RANGE = 100
WARMUP = 245
END_ANALYSIS = 1245

def collect_neighbors(file_path):
    tree = ET.parse(file_path)
    root = tree.getroot()

    all_neighbors = []

    for timestep in root.findall("timestep"):

        time = float(timestep.get("time"))

        if not (WARMUP <= time <= END_ANALYSIS):
            continue

        vehicles = []

        for v in timestep.findall("vehicle"):
            x = float(v.get("x"))
            y = float(v.get("y"))
            vehicles.append((x, y))

        for i in range(len(vehicles)):
            count = 0
            for j in range(len(vehicles)):
                if i != j:
                    dx = vehicles[i][0] - vehicles[j][0]
                    dy = vehicles[i][1] - vehicles[j][1]
                    dist = math.sqrt(dx*dx + dy*dy)

                    if dist <= RANGE:
                        count += 1

            all_neighbors.append(count)

    return all_neighbors

# cenário LOW apenas
low_neighbors = collect_neighbors("low/input/fcd_low.xml")

plt.figure(figsize=(7,6))

parts = plt.violinplot(
    [low_neighbors],
    positions=[1],
    widths=0.7,
    showmeans=True,
    showmedians=True,
    showextrema=False
)

for body in parts['bodies']:
    body.set_facecolor("royalblue")
    body.set_edgecolor("black")
    body.set_alpha(0.5)

parts['cmeans'].set_color('red')
parts['cmedians'].set_color('black')

plt.xticks([1], ['LOW'])
plt.ylabel("Number of Neighbors")
plt.title("Neighbor Distribution - LOW Scenario")
plt.grid(True, axis='y', alpha=0.3)

plt.tight_layout()
plt.show()