import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("neighbors_low.csv")

# garantir que os rótulos estão padronizados
df["type"] = df["type"].str.replace("__","_")

# aplicar o recorte temporal
df = df[(df["time"] >= 0) & (df["time"] <= 1000)]

# renomear tipos para legenda
df["vehicle_type"] = df["type"].replace({
    "car_passenger": "Carro",
    "moto_motorcycle": "Motocicleta"
})

sns.set_style("whitegrid")

plt.figure(figsize=(6,5))

sns.boxplot(
    data=df,
    x="vehicle_type",
    y="neighbors"
)

plt.title("Boxplot do Número de Vizinhos por Veículo - Cenário de Baixa Densidade")
plt.xlabel("Tipo de Veículo")
plt.ylabel("Número de Vizinhos")

plt.tight_layout()
plt.savefig("boxplot_low_neighbors_oficial.png", dpi=300)

plt.show()