
import csv

series_file = r"C:\Users\NewAdmin\Downloads\GSE326778_series_matrix.txt"

expression_file = r"C:\Users\NewAdmin\Downloads\GSE326778_normalized_data.txt\GSE326778_normalized_data.txt"

titles = []

# Extract sample titles
with open(series_file, "r", encoding="utf-8") as file:
    for line in file:
        if line.startswith("!Sample_title"):
            values = next(csv.reader([line], delimiter="\t"))

            titles = [
                value.replace("breast cancer_", "").strip()
                for value in values[1:]
            ]
            break

# Find the actual expression matrix header
expression_samples = []

with open(expression_file, "r", encoding="utf-8") as file:
    for line in file:
        if line.startswith("ID_REF"):
            expression_samples = [
                value.strip()
                for value in line.rstrip("\n").split("\t")[1:]
            ]
            break

print("SAMPLE MAPPING VERIFICATION")
print("---------------------------")

print("Series Matrix samples:", len(titles))
print("Expression matrix samples:", len(expression_samples))

if titles == expression_samples:
    print("\nSUCCESS: All sample IDs match in the same order!")

else:
    matching = sum(
        1 for a, b in zip(titles, expression_samples) if a == b
    )

    print("\nMISMATCH DETECTED!")
    print("Matching positions:", matching)
    print("First Series Matrix IDs:", titles[:10])
    print("First expression IDs:", expression_samples[:10])
