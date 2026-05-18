import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt

START = 0
END = 1000

tree = ET.parse("fcd_high.xml")
root = tree.getroot()

times = []
cars = []
motos = []

for timestep in root.findall("timestep"):
    time = float(timestep.get("time"))

    if time < START or time > END:
        continue

    car_count = 0
    moto_count = 0

    for v in timestep.findall("vehicle"):
        vtype = v.get("type")

        # padronização
        if vtype == "car__passenger":
            vtype = "car_passenger"
        elif vtype == "moto__motorcycle":
            vtype = "moto_motorcycle"

        if vtype == "car_passenger":
            car_count += 1
        elif vtype == "moto_motorcycle":
            moto_count += 1

    times.append(time)
    cars.append(car_count)
    motos.append(moto_count)

plt.figure(figsize=(8, 5))

plt.plot(times, cars, label="Cars", linewidth=2)
plt.plot(times, motos, label="Motorcycles", linewidth=2)

plt.xlabel("Tempo (s)")
plt.ylabel("Veículos em Circulação")
plt.title("Distribuição por tipos de veículos em Densidade Alta")
plt.grid(True, alpha=0.3)
plt.legend()

plt.xlim(START, END)
plt.ylim(0, max(cars + motos) + 5)

plt.tight_layout()
plt.subplots_adjust(left=0.15)

plt.savefig("vehicle_type_timeline_high.png", dpi=300)

plt.show()