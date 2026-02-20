import os
import pandas as pd

def generate_report():
    df = pd.read_csv("outputs/collision_predictions.csv")

    total_cases = len(df)
    high_risk_cases = (df["predicted_collision_probability"] > 0.8).sum()
    medium_risk_cases = ((df["predicted_collision_probability"] > 0.65) & (df["predicted_collision_probability"] <= 0.8)).sum()
    low_risk_cases = (df["predicted_collision_probability"] <= 0.65).sum()

    report = []
    report.append("AI SATELLITE COLLISION AVOIDANCE REPORT")
    report.append("=" * 70)
    report.append(f"Total Orbital Encounters Analyzed: {total_cases}")
    report.append(f"High Risk Encounters (>0.80): {high_risk_cases}")
    report.append(f"Medium Risk Encounters (0.65 - 0.80): {medium_risk_cases}")
    report.append(f"Low Risk Encounters (<0.65): {low_risk_cases}")
    report.append("=" * 70)

    top_risks = df.sort_values("predicted_collision_probability", ascending=False).head(10)

    report.append("\nTOP 10 MOST DANGEROUS ENCOUNTERS:\n")

    for i, row in top_risks.iterrows():
        report.append(f"Encounter ID: {i}")
        report.append(f"Relative Speed (km/s): {row['relative_speed_kms']:.2f}")
        report.append(f"Distance (km): {row['distance_km']:.2f}")
        report.append(f"Altitude Difference (km): {row['altitude_diff_km']:.2f}")
        report.append(f"Inclination Difference (deg): {row['inclination_diff_deg']:.2f}")
        report.append(f"Time to Closest Approach (min): {row['time_to_closest_approach_min']:.2f}")
        report.append(f"Collision Probability: {row['predicted_collision_probability']:.4f}")
        report.append("-" * 70)

    os.makedirs("outputs", exist_ok=True)
    report_path = "outputs/collision_risk_report.txt"

    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(report))

    print("✅ Report generated:", report_path)

if __name__ == "__main__":
    generate_report()
