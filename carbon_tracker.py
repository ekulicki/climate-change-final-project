import subprocess
import os
from codecarbon import EmissionsTracker

os.makedirs("./emissions", exist_ok=True)

qmd_files = ["notebooks/01_data_cleaning.qmd", "notebooks/02_eda.qmd", "notebooks/03_supervised_learning.qmd", "notebooks/04_unsupervised_learning.qmd"]

with EmissionsTracker(project_name="quarto-pipeline", output_dir="./emissions") as tracker:
    for qmd in qmd_files:
        subprocess.run(["quarto", "render", qmd], check=True)

print(f"Total emissions across all 4 files: {tracker.final_emissions:.6f} kg CO2eq")