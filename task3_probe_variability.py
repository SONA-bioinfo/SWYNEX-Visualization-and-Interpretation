
import csv
import numpy as np
import matplotlib.pyplot as plt

expression_file = r"C:\Users\NewAdmin\Downloads\GSE326778_normalized_data.txt\GSE326778_normalized_data.txt"

output_file = r"C:\Users\NewAdmin\Downloads\GSE326778_probe_mean_variability.png"

probe_ids = []
means = []
standard_deviations = []

with open(expression_file, "r", encoding="utf-8") as file:

    for line in file:

        if line.startswith("ID_REF"):
            continue

        if line.startswith("#") or not line.strip():
            continue

        values = line.rstrip("\n").split("\t")

        if len(values) != 1153:
            continue

        try:
            expression = np.array(
                [float(value) for value in values[1:]],
                dtype=float
            )

            probe_ids.append(values[0])
            means.append(np.mean(expression))
            standard_deviations.append(np.std(expression))

        except ValueError:
            continue

# Create scatter plot
plt.figure(figsize=(10, 6))

plt.scatter(
    means,
    standard_deviations,
    alpha=0.4,
    s=8
)

plt.xlabel("Mean Normalized Expression")
plt.ylabel("Standard Deviation")
plt.title("Mean Expression vs Variability Across 22,283 Probes")

plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(output_file, dpi=300)
plt.show()

print("\nPROBE VARIABILITY ANALYSIS COMPLETED!")
print("Total probes analyzed:", len(probe_ids))
print("Saved to:", output_file)
