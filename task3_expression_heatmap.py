
import csv
import numpy as np
import matplotlib.pyplot as plt

expression_file = r"C:\Users\NewAdmin\Downloads\GSE326778_normalized_data.txt\GSE326778_normalized_data.txt"

metadata_file = r"C:\Users\NewAdmin\Downloads\GSE326778_stage_metadata_matched.csv"

output_file = r"C:\Users\NewAdmin\Downloads\GSE326778_expression_heatmap.png"

stages = ["I", "IIA", "IIB", "III", "IV"]

# Step 1: Load matched metadata
sample_stage = {}

with open(metadata_file, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        sample_stage[row["Sample_ID"]] = row["AJCC_Stage"]

# Step 2: Read expression matrix
selected_samples = []
selected_stages = []
probe_ids = []
expression_rows = []

with open(expression_file, "r", encoding="utf-8") as file:

    for line in file:

        if line.startswith("ID_REF"):
            header = line.rstrip("\n").split("\t")
            all_samples = header[1:]

            for stage in stages:
                matching = [
                    sample for sample in all_samples
                    if sample_stage.get(sample) == stage
                ]

                chosen = matching[:10]

                selected_samples.extend(chosen)
                selected_stages.extend([stage] * len(chosen))

            selected_indices = [
                all_samples.index(sample)
                for sample in selected_samples
            ]

            continue

        if line.startswith("#") or not line.strip():
            continue

        if not selected_samples:
            continue

        values = line.rstrip("\n").split("\t")

        if len(values) != len(all_samples) + 1:
            continue

        try:
            expression = [
                float(values[index + 1])
                for index in selected_indices
            ]
        except ValueError:
            continue

        probe_ids.append(values[0])
        expression_rows.append(expression)

# Step 3: Convert to NumPy array
matrix = np.array(expression_rows, dtype=float)

print("Expression matrix shape:", matrix.shape)
print("Selected samples:", len(selected_samples))

# Step 4: Find 30 most variable probes
variances = np.var(matrix, axis=1)

top_indices = np.argsort(variances)[-30:]

top_matrix = matrix[top_indices]
top_probe_ids = [probe_ids[i] for i in top_indices]

# Step 5: Row-wise Z-score normalization
row_means = np.mean(top_matrix, axis=1, keepdims=True)
row_stds = np.std(top_matrix, axis=1, keepdims=True)

z_matrix = (top_matrix - row_means) / row_stds

# Step 6: Create heatmap
plt.figure(figsize=(16, 9))

plt.imshow(
    z_matrix,
    aspect="auto",
    cmap="RdBu_r",
    interpolation="nearest",
    vmin=-2,
    vmax=2
)

plt.colorbar(label="Expression Z-score")

plt.xticks(
    range(len(selected_samples)),
    selected_samples,
    rotation=90,
    fontsize=7
)

plt.yticks(
    range(len(top_probe_ids)),
    top_probe_ids,
    fontsize=7
)

plt.xlabel("Selected Samples (10 per Stage)")
plt.ylabel("Top 30 Variable Probes")
plt.title("Expression Heatmap of Highly Variable Probes Across Breast Cancer Stages")

plt.tight_layout()
plt.savefig(output_file, dpi=300)
plt.show()

print("\nHEATMAP CREATED SUCCESSFULLY!")
print("Selected samples per stage:")

for stage in stages:
    print(stage, ":", selected_stages.count(stage))

print("\nSelected variable probes:", len(top_probe_ids))
print("Saved to:", output_file)
