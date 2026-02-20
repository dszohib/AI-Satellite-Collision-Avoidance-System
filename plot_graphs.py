import os
import pandas as pd
import matplotlib.pyplot as plt

def plot_graphs():
    os.makedirs("outputs", exist_ok=True)

    df = pd.read_csv("outputs/collision_predictions.csv")

    plt.figure(figsize=(8, 5))
    plt.hist(df["predicted_collision_probability"], bins=30)
    plt.title("Collision Risk Probability Distribution")
    plt.xlabel("Collision Probability")
    plt.ylabel("Count")
    plt.tight_layout()

    plt.savefig("outputs/risk_distribution.png")
    plt.close()

    print("✅ Graph saved: outputs/risk_distribution.png")

if __name__ == "__main__":
    plot_graphs()
