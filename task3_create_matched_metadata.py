
import csv
from collections import Counter

series_file = r"C:\Users\NewAdmin\Downloads\GSE326778_series_matrix.txt"

expression_file = r"C:\Users\NewAdmin\Downloads\GSE326778_normalized_data.txt\GSE326778_normalized_data.txt"

output_file = r"C:\Users\NewAdmin\Downloads\GSE326778_stage_metadata_matched.csv"

sample_titles = []
geo_ids = []
stage_values = []

# Read the three required metadata rows
with open(series_file, "r", encoding="utf-8") as file:
    for line in file:

        if line.startswith("!Sample_title"):
            sample_titles = next(
                csv.reader([line], delimiter="\t")
            )[1:]

        elif line.startswith("!Sample_geo_accession"):
            geo_ids = next(
                csv.reader([line], delimiter="\t")
            )[1:]

        elif (
            line.startswith("!Sample_characteristics_ch1")
            and "ajcc stage" in line.lower()
            and not stage_values
        ):
            stage_values = next(
                csv.reader([line], delimiter="\t")
            )[1:]

# Convert titles to expression matrix sample IDs
sample_ids = [
    title.replace("breast cancer_", "").strip()
    for title in sample_titles
]

# Verify expression matrix sample order
expression_samples = []

with open(expression_file, "r", encoding="utf-8") as file:
    for line in file:
        if line.startswith("ID_REF"):
            expression_samples = line.rstrip("\n").split("\t")[1:]
            break

# Validate before creating output
if not (
    len(sample_ids) == len(geo_ids) == len(stage_values) == 1152
):
    raise ValueError("Metadata row lengths do not match 1,152 samples.")

if sample_ids != expression_samples:
    raise ValueError("Sample IDs do not match. Output not created.")

# Extract AJCC stage
stages = []

for value in stage_values:
    value = value.strip()

    if ":" in value:
        stage = value.split(":", 1)[1].strip().upper()
    else:
        stage = ""

    stages.append(stage)

valid_stages = {"I", "IIA", "IIB", "III", "IV"}

if not all(stage in valid_stages for stage in stages):
    raise ValueError("Missing or unrecognized AJCC stage found.")

# Write matched metadata
with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["Sample_ID", "GEO_ID", "AJCC_Stage"])

    for sample, geo, stage in zip(sample_ids, geo_ids, stages):
        writer.writerow([sample, geo, stage])

# Report results
counts = Counter(stages)

print("MATCHED METADATA CREATED SUCCESSFULLY!")
print("Total samples:", len(sample_ids))
print("Sample mapping verified: YES")
print("Missing stages:", stages.count(""))

print("\nStage distribution:")

for stage in ["I", "IIA", "IIB", "III", "IV"]:
    print(stage, ":", counts[stage])

print("\nSaved to:")
print(output_file)
