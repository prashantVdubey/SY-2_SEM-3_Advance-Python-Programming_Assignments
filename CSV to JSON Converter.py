import csv
import json


def csv_to_json(csv_filepath, json_filepath):
    records = []

    # 1. Read CSV rows as dictionaries
    with open(csv_filepath, mode="r", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            records.append(row)

    # 2. Write the list of dictionaries to a formatted JSON file
    with open(json_filepath, mode="w", encoding="utf-8") as json_file:
        json.dump(records, json_file, indent=4)

    print(f"Successfully converted {len(records)} rows from '{csv_filepath}' to '{json_filepath}'.")


if __name__ == "__main__":
    # Creating a sample CSV file so the script runs standalone
    with open("students.csv", mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Roll_No", "Name", "Branch"])
        writer.writerow(["35", "Prashant", "CSE"])
        writer.writerow(["36", "Rohan", "CSE"])

    csv_to_json("students.csv", "students.json")
