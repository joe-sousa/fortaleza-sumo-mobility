import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("neighbors_medium.csv")

# padronizar
df["type"] = df["type"].str.replace("__","_")

# filtrar tempo
df = df[(df["time"] >= 200) & (df["time"] <= 1200)]

# renomear tipos
df["vehicle_type"] = df["type"].replace({
    "car_passenger": "Carro",
    "moto_motorcycle": "Motocicleta"
})

df_mean_time = df.groupby(["time", "vehicle_type"])["neighbors"].mean().reset_index()

sns.set_style("whitegrid")

plt.figure(figsize=(6,5))

sns.boxplot(
    data=df_mean_time,
    x="vehicle_type",
    y="neighbors",
    palette="Set2"
)

plt.title("Boxplot da Média de Vizinhos ao Longo do Tempo - Média Densidade")
plt.xlabel("Tipo de Veículo")
plt.ylabel("Média de Vizinhos")

plt.tight_layout()
plt.savefig("boxplot_media_vizinhos_high.png", dpi=300)

plt.show()