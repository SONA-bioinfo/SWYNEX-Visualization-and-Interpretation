
import csv

# Input and output file paths
series_file = r"C:\Users\NewAdmin\Downloads\GSE326778_series_matrix.txt"

output_file = r"C:\Users\NewAdmin\Downloads\GSE326778_stage_metadata.csv"

sample_ids = []
stage_values = None

print("Reading Series Matrix file...")

with open(series_file, "r", encoding="utf-8", errors="replace") as file:

    for line in file:

        if line.startswith("!Sample_geo_accession"):
            row = next(csv.reader([line], delimiter="\t"))
            sample_ids = row[1:]

        elif line.startswith("!Sample_characteristics_ch1"):
            row = next(csv.reader([line], delimiter="\t"))

            if any("ajcc stage" in value.lower() for value in row[1:]):
                stage_values = row[1:]
                break

if not sample_ids:
    print("ERROR: Sample IDs were not found.")

elif stage_values is None:
    print("ERROR: AJCC stage information was not found.")

elif len(sample_ids) != len(stage_values):
    print("ERROR: Sample ID and stage counts do not match.")

else:
    stage_counts = {}

    with open(output_file, "w", newline="", encoding="utf-8") as csvfile:

        writer = csv.writer(csvfile)

        writer.writerow(["Sample_ID", "AJCC_Stage"])

        for sample, stage_text in zip(sample_ids, stage_values):

            stage = stage_text.split(":", 1)[-1].strip()

            writer.writerow([sample, stage])

            stage_counts[stage] = stage_counts.get(stage, 0) + 1

    print("\nSTAGE EXTRACTION COMPLETED!")
    print("Total samples:", len(sample_ids))

    print("\nCancer stage distribution:")

    for stage, count in sorted(stage_counts.items()):
        print(stage, ":", count)

    print("\nOutput saved:")
    print(output_file)
