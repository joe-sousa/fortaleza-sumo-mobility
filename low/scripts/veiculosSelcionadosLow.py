import xml.etree.ElementTree as ET
import random

FILE = "fcd_low.xml"

START = 750
END = 2000

tree = ET.parse(FILE)
root = tree.getroot()

selected_timestep = None

# pegar um timestep dentro do intervalo
for timestep in root.findall("timestep"):
    time = float(timestep.get("time"))

    if START <= time <= END:
        selected_timestep = timestep
        break  # pega o primeiro válido (simples)

# ou você pode pegar aleatório depois (te mostro já)

# extrair veículos
vehicles = []

for v in selected_timestep.findall("vehicle"):
    vid = v.get("id")
    x = float(v.get("x"))
    y = float(v.get("y"))
    vtype = v.get("type")

    vehicles.append((vid, x, y, vtype))

print(f"\nTotal de veículos no timestep: {len(vehicles)}")

# selecionar subconjunto (ex: 5 veículos)
sample = random.sample(vehicles, min(5, len(vehicles)))

print("\nVeículos selecionados:")
for v in sample:
    print(v)