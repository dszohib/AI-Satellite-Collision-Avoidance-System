import os
import numpy as np
import pandas as pd

def generate_dataset(samples=3000):
    np.random.seed(42)

    # Orbital features
    relative_speed_kms = np.random.uniform(0.1, 15, samples)
    distance_km = np.random.uniform(0.01, 50, samples)
    altitude_diff_km = np.random.uniform(0, 500, samples)
    inclination_diff_deg = np.random.uniform(0, 90, samples)
    time_to_closest_approach_min = np.random.uniform(0, 300, samples)

    # Collision risk logic (synthetic rule)
    risk_score = (
        (15 - distance_km) * 2 +
        relative_speed_kms * 3 +
        (500 - altitude_diff_km) * 0.01 +
        (90 - inclination_diff_deg) * 0.05 +
        (300 - time_to_closest_approach_min) * 0.03
    )

    probability = 1 / (1 + np.exp(-0.08 * (risk_score - 20)))

    collision_event = (probability > 0.65).astype(int)

    df = pd.DataFrame({
        "relative_speed_kms": relative_speed_kms,
        "distance_km": distance_km,
        "altitude_diff_km": altitude_diff_km,
        "inclination_diff_deg": inclination_diff_deg,
        "time_to_closest_approach_min": time_to_closest_approach_min,
        "collision_event": collision_event
    })

    os.makedirs("data", exist_ok=True)
    df.to_csv("data/satellite_traffic.csv", index=False)

    print("✅ Dataset generated successfully: data/satellite_traffic.csv")

if __name__ == "__main__":
    generate_dataset()
