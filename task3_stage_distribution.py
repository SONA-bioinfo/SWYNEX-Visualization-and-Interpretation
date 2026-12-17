
import csv
import matplotlib.pyplot as plt

input_file = r"C:\Users\NewAdmin\Downloads\GSE326778_stage_metadata.csv"

stage_counts = {}

with open(input_file, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        stage = row["AJCC_Stage"]
        stage_counts[stage] = stage_counts.get(stage, 0) + 1

stages = ["I", "IIA", "IIB", "III", "IV"]
counts = [stage_counts[stage] for stage in stages]

plt.figure(figsize=(9, 6))
bars = plt.bar(stages, counts)

plt.title("Distribution of Breast Cancer Samples by AJCC Stage")
plt.xlabel("AJCC Cancer Stage")
plt.ylabel("Number of Samples")

for bar, count in zip(bars, counts):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        str(count),
        ha="center",
        va="bottom"
    )

plt.tight_layout()

output_file = r"C:\Users\NewAdmin\Downloads\GSE326778_stage_distribution.png"

plt.savefig(output_file, dpi=300)
plt.show()

print("Chart saved successfully:")
print(output_file)
