
import csv
import matplotlib.pyplot as plt
from collections import defaultdict

expression_file = r"C:\Users\NewAdmin\Downloads\GSE326778_normalized_data.txt\GSE326778_normalized_data.txt"

metadata_file = r"C:\Users\NewAdmin\Downloads\GSE326778_stage_metadata_matched.csv"

output_file = r"C:\Users\NewAdmin\Downloads\GSE326778_stage_expression_distribution.png"

# Load sample-stage metadata
sample_stage = {}

with open(metadata_file, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        sample_stage[row["Sample_ID"]] = row["AJCC_Stage"]

# Prepare expression values for each stage
stage_values = defaultdict(list)

stages = ["I", "IIA", "IIB", "III", "IV"]

# Read expression matrix
with open(expression_file, "r", encoding="utf-8") as file:

    for line_number, line in enumerate(file):

        # Find actual expression header
        if line.startswith("ID_REF"):
            header = line.rstrip("\n").split("\t")
            sample_ids = header[1:]
            continue

        # Skip template and comment lines
        if line.startswith("#") or not line.strip():
            continue

        if line_number < 8:
            continue

        values = line.rstrip("\n").split("\t")

        if len(values) != len(sample_ids) + 1:
            continue

        for sample_id, value in zip(sample_ids, values[1:]):

            stage = sample_stage.get(sample_id)

            if stage in stages:
                try:
                    stage_values[stage].append(float(value))
                except ValueError:
                    pass

# Create boxplot
plot_data = [stage_values[stage] for stage in stages]

plt.figure(figsize=(10, 6))

plt.boxplot(
    plot_data,
    tick_labels=stages,
    showfliers=False
)

plt.xlabel("AJCC Cancer Stage")
plt.ylabel("Normalized Expression Value")
plt.title("Overall Gene Expression Distribution Across Cancer Stages")

plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()

plt.savefig(output_file, dpi=300)
plt.show()

print("\nCHART CREATED SUCCESSFULLY!")

for stage in stages:
    print(stage, ":", len(stage_values[stage]), "expression values")

print("\nSaved to:")
print(output_file)
