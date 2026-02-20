import os

def run_pipeline():
    print("\n🚀 Running AI Satellite Collision Avoidance Pipeline...\n")

    print("STEP 1: Generating Dataset...")
    os.system("python generate_dataset.py")

    print("\nSTEP 2: Training Model...")
    os.system("python train_model.py")

    print("\nSTEP 3: Predicting Collision Risk...")
    os.system("python predict_collision.py")

    print("\nSTEP 4: Plotting Risk Distribution...")
    os.system("python plot_graphs.py")

    print("\nSTEP 5: Generating Report...")
    os.system("python generate_report.py")

    print("\n✅ PIPELINE COMPLETED SUCCESSFULLY!")
    print("📌 Check outputs/ folder.\n")

if __name__ == "__main__":
    run_pipeline()
