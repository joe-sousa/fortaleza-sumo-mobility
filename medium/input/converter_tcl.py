"""
#!/usr/bin/env python3
import xml.etree.ElementTree as ET
import math

fcd_file = "fcd_medium-boxbike.xml"
out = "urban-medium-cutted-boxbike.tcl"

tree = ET.parse(fcd_file)
root = tree.getroot()

tracks = {}

# 1. Coleta trajetórias
for timestep in root.findall("timestep"):
    t = float(timestep.attrib["time"])
    for v in timestep.findall("vehicle"):
        vid = v.attrib["id"]
        x = float(v.attrib["x"])
        y = float(v.attrib["y"])

        if vid not in tracks:
            tracks[vid] = []
        tracks[vid].append((t, x, y))

# 2. Geração do TCL
with open(out, "w") as f:
    f.write("# Mobility file generated from SUMO FCD (convertido)\n\n")

    for i, (vid, samples) in enumerate(tracks.items()):

        if len(samples) < 2:
            continue  # ignora veículos sem movimento

        f.write(f"# Vehicle {vid} -> node {i}\n")

        #  POSIÇÃO INICIAL (ESSENCIAL)
        t0, x0, y0 = samples[0]
        f.write(f"$node_({i}) set X_ {x0}\n")
        f.write(f"$node_({i}) set Y_ {y0}\n\n")

        #  MOVIMENTO COM VELOCIDADE REAL
        for j in range(1, len(samples)):
            t_prev, x_prev, y_prev = samples[j-1]
            t_curr, x_curr, y_curr = samples[j]

            dt = t_curr - t_prev
            if dt <= 0:
                continue

            dist = math.sqrt((x_curr - x_prev)**2 + (y_curr - y_prev)**2)
            speed = dist / dt

            f.write(f'$ns_ at {t_curr:.2f} "$node_({i}) setdest {x_curr} {y_curr} {speed:.2f}"\n')

        f.write("\n")

print("TCL convertido gerado com sucesso!")
"""

#!/usr/bin/env python3

import xml.etree.ElementTree as ET
import math

# ==========================
# CONFIGURAÇÃO DA JANELA
# ==========================
START_TIME = 596.0
END_TIME = 696.0

fcd_file = "fcd-medium-10-90-no-infra-fixed.xml"
out = "urban-medium-moto-no-infra-596-696-10moto_90car-fixed.tcl"
tree = ET.parse(fcd_file)
root = tree.getroot()

tracks = {}

print("Lendo FCD...")

# ==========================
# COLETA TRAJETÓRIAS
# ==========================
for timestep in root.findall("timestep"):

    t_original = float(timestep.attrib["time"])

    # Mantém apenas a janela desejada
    if t_original < START_TIME or t_original > END_TIME:
        continue

    # Reindexa o tempo
    t = t_original - START_TIME

    for v in timestep.findall("vehicle"):

        vid = v.attrib["id"]
        x = float(v.attrib["x"])
        y = float(v.attrib["y"])

        if vid not in tracks:
            tracks[vid] = []

        tracks[vid].append((t, x, y))

# ==========================
# REMOVE VEÍCULOS SEM MOVIMENTO
# ==========================
valid_tracks = {
    vid: samples
    for vid, samples in tracks.items()
    if len(samples) >= 2
}

print(f"Veículos encontrados na janela: {len(valid_tracks)}")

# ==========================
# GERA TCL
# ==========================
with open(out, "w") as f:

    f.write("# Mobility file generated from SUMO FCD\n")
    f.write("# Time window: 596s - 696s\n")
    f.write("# Reindexed to: 0s - 100s\n\n")

    for i, (vid, samples) in enumerate(valid_tracks.items()):

        f.write(f"# Vehicle {vid} -> node {i}\n")

        # posição inicial
        t0, x0, y0 = samples[0]

        f.write(f"$node_({i}) set X_ {x0}\n")
        f.write(f"$node_({i}) set Y_ {y0}\n\n")

        # movimentação
        for j in range(1, len(samples)):

            t_prev, x_prev, y_prev = samples[j - 1]
            t_curr, x_curr, y_curr = samples[j]

            dt = t_curr - t_prev

            if dt <= 0:
                continue

            dist = math.sqrt(
                (x_curr - x_prev) ** 2 +
                (y_curr - y_prev) ** 2
            )

            speed = dist / dt

            f.write(
                f'$ns_ at {t_curr:.2f} '
                f'"$node_({i}) setdest '
                f'{x_curr:.2f} {y_curr:.2f} {speed:.2f}"\n'
            )

        f.write("\n")

print("TCL convertido gerado com sucesso!")
print(f"Arquivo: {out}")
print(f"Janela utilizada: {START_TIME} -> {END_TIME}")
print(f"Duração final: {END_TIME - START_TIME} segundos")
print(f"Veículos convertidos: {len(valid_tracks)}")