import xml.etree.ElementTree as ET
import pandas as pd
import matplotlib.pyplot as plt

# ============================
# CONFIGURAÇÕES
# ============================

FCD_FILE = "fcd-medium-10-90-no-infra-fixed.xml"

START_TIME = 245
END_TIME   = 1245

# ============================
# PARSE DO FCD
# ============================

tree = ET.parse(FCD_FILE)
root = tree.getroot()

# ============================
# ARMAZENAR RESULTADOS
# ============================

times = []
cars  = []
motos = []
total = []

# ============================
# PROCESSAR TIMESTEPS
# ============================

for timestep in root.findall("timestep"):

    time = float(timestep.attrib["time"])

    # filtra janela estabilizada
    if time < START_TIME or time > END_TIME:
        continue

    # normaliza para 0-1000
    normalized_time = time - START_TIME

    car_count = 0
    moto_count = 0

    vehicles = timestep.findall("vehicle")

    for veh in vehicles:

        vtype = veh.attrib.get("type", "")

        if "car" in vtype:
            car_count += 1

        elif "moto" in vtype:
            moto_count += 1

    times.append(normalized_time)

    cars.append(car_count)

    motos.append(moto_count)

    total.append(car_count + moto_count)

# ============================
# DATAFRAME
# ============================

df = pd.DataFrame({
    "time": times,
    "cars": cars,
    "motos": motos,
    "total": total
})

print(df.head())

# ============================
# PLOT
# ============================

plt.figure(figsize=(12,6))

plt.plot(
    df["time"],
    df["cars"],
    label="Carros"
)

plt.plot(
    df["time"],
    df["motos"],
    label="Motos"
)

plt.plot(
    df["time"],
    df["total"],
    label="Total",
    linestyle="--"
)

plt.xlabel("Tempo (s)")

plt.ylabel("Quantidade de veículos")

plt.title(
    "MEDIUM - Quantidade de veículos no cenário ao longo do tempo 10moto/90car No Infra"
)

plt.legend()

plt.grid(True)

plt.tight_layout()

plt.show()