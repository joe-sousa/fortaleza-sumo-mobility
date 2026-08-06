import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt
import statistics

WARMUP = 245
END_ANALYSIS = 1245

def process_file(path):
    tree = ET.parse(path)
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

    return times, running

# caminhos dos arquivos
low_path = "/home/joel/Downloads/sumo/fortaleza/low/input/summary_low.xml"
medium_path = "/home/joel/Downloads/sumo/fortaleza/medium/input/summary_medium_fixed.xml"
high_path = "/home/joel/Downloads/sumo/fortaleza/high/input/summary_high.xml"

# processar
times_low, running_low = process_file(low_path)
times_med, running_med = process_file(medium_path)
times_high, running_high = process_file(high_path)

# estatísticas
def print_stats(name, data):
    print(f"===== {name} =====")
    print("Mean:", round(statistics.mean(data),2))
    print("Median:", statistics.median(data))
    print("Max:", max(data))
    print()

print_stats("LOW", running_low)
print_stats("MEDIUM", running_med)
print_stats("HIGH", running_high)

# gráfico
plt.figure(figsize=(10,6))

plt.plot(times_low, running_low, label="Baixa Densidade", linewidth=2)
plt.plot(times_med, running_med, label="Média Densidade", linewidth=2)
plt.plot(times_high, running_high, label="Alta Densidade", linewidth=2)

plt.xlabel("Tempo (s)", fontsize=14)
plt.ylabel("Veículos em Circulação", fontsize=14)
plt.title("Comparação de Densidades Veiculares (LOW vs MEDIUM vs HIGH)", fontsize=14)

plt.legend(
    fontsize=12,
    loc='upper center',
    bbox_to_anchor=(0.5, -0.13),
    ncol=3
)

plt.subplots_adjust(bottom=0.20)

plt.grid(True)

plt.show()