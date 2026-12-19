import csv


input_file = "data/stat mini project dataset.csv"
output_file = "data/watch_time_anonymized.csv"

with open(input_file, "r", encoding="utf-8-sig", newline="") as infile:
    reader = csv.DictReader(infile)

    # Identify personal information columns
    columns_to_remove = {
        "name",
        "email address","timestamp","any comments on your watching habits?"
    }

    remaining_columns = [
        col for col in reader.fieldnames
        if col.strip().lower() not in columns_to_remove
    ]

    with open(output_file, "w", encoding="utf-8-sig", newline="") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=remaining_columns)
        writer.writeheader()

        count = 0
        for row in reader:
            clean_row = {
                col: row[col] for col in remaining_columns
            }
            writer.writerow(clean_row)
            count += 1

print("Anonymised dataset created!")
print("Responses preserved:", count)
print("Removed columns: Name and Email address")
print("Remaining columns:", remaining_columns)



