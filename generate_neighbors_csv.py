import xml.etree.ElementTree as ET
import numpy as np
import pandas as pd

RANGE = 50

scenarios = {
    "LOW": "low/input/fcd_low.xml",
    "MEDIUM": "medium/input/fcd_medium.xml",
    "HIGH": "high/input/fcd_high.xml"
}

def compute_neighbors(pos):

    pos = np.array(pos)
    n = len(pos)

    if n <= 1:
        return np.zeros(n)

    diff = pos[:,None,:] - pos[None,:,:]
    dist2 = np.sum(diff**2, axis=2)

    neigh = dist2 <= RANGE**2
    np.fill_diagonal(neigh, False)

    return neigh.sum(axis=1)


for scenario,file in scenarios.items():

    print("Processing:", scenario)

    rows = []

    context = ET.iterparse(file, events=("start","end"))

    vehicles = []
    time = None

    for event,elem in context:

        if event == "start" and elem.tag == "timestep":

            time = float(elem.attrib["time"])
            vehicles = []

        elif event == "end" and elem.tag == "vehicle":

            vid = elem.attrib["id"]
            vtype = elem.attrib["type"]

            x = float(elem.attrib["x"])
            y = float(elem.attrib["y"])

            vehicles.append((vid,vtype,x,y))

        elif event == "end" and elem.tag == "timestep":

            if len(vehicles) > 0:

                positions = [(v[2],v[3]) for v in vehicles]

                neighbors = compute_neighbors(positions)

                for i,v in enumerate(vehicles):

                    rows.append({
                        "time":time,
                        "vehicle_id":v[0],
                        "type":v[1],
                        "neighbors":int(neighbors[i]),
                        "scenario":scenario
                    })

            elem.clear()

    df = pd.DataFrame(rows)

    out = f"neighbors_{scenario.lower()}.csv"

    df.to_csv(out,index=False)

    print("Saved:",out)