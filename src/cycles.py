# loads EPA drive cycles
import pandas as pd

MPH_TO_MPS = 0.44704

def load_cycle(path):
    df = pd.read_csv(path, sep="\t", skiprows=2, header=None,
                     names=["time_s", "speed_mph"])
    df["speed_mps"] = df["speed_mph"] * MPH_TO_MPS
    return df["time_s"].to_numpy(), df["speed_mps"].to_numpy()
