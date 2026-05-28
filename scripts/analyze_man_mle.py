import csv
from collections import Counter
from pathlib import Path

data_path = Path("data/man_mle_classified_sample_revised.csv")
out_path = Path("data/summary_counts_revised.csv")

counts = Counter()
total = 0

with data_path.open(newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        counts[row["Revised category"]] += 1
        total += 1

# Include this category even though it is absent in the sample.
counts.setdefault("First-person pronoun", 0)

with out_path.open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Function of man", "Count", "Percentage"])
    for category, count in counts.items():
        writer.writerow([category, count, f"{count / total * 100:.0f}%"])

print(f"Analysed {total} sentences.")
for category, count in counts.items():
    print(f"{category}: {count} ({count / total * 100:.0f}%)")
