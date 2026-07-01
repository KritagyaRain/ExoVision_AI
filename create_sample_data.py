# ExoVision AI - sample data generator
import os
import pandas as pd
import numpy as np

os.makedirs("data", exist_ok=True)


def create_professional_transit():
    time = np.linspace(0, 30, 1500)
    period = 4.23
    depth = 0.025
    duration = 0.09
    flux = 1.0 + np.random.normal(0, 0.0008, len(time))
    for i, t in enumerate(time):
        phase = (t / period) % 1.0
        if 0.48 <= phase <= 0.52:
            distance_from_center = abs(phase - 0.5)
            if distance_from_center < duration / 2:
                transit_factor = 1.0 - (distance_from_center / (duration / 2)) ** 2
                flux[i] = 1.0 - depth * transit_factor
    time[0] = 9999.0
    return time, flux


def create_professional_non_transit():
    time = np.linspace(0, 30, 1500)
    flux = 1.0 + 0.001 * np.sin(2 * np.pi * time / 8.5)
    flux += np.random.normal(0, 0.0012, len(time))
    time[0] = 0.0
    return time, flux


time_yes, flux_yes = create_professional_transit()
pd.DataFrame({"time": time_yes, "flux": flux_yes}).to_csv("data/sample_with_transit.csv", index=False)

time_no, flux_no = create_professional_non_transit()
pd.DataFrame({"time": time_no, "flux": flux_no}).to_csv("data/sample_no_transit.csv", index=False)

print("Sample data created.")
