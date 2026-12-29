import csv

input_file = "practice-data.csv"
output_file = "prototype-output.csv"

with open(input_file, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    results = []

    for record in reader:
        value = float(record["value"])
        threshold = float(record["threshold"])

        if value > threshold:
            result = "ALERT"
        else:
            result = "NORMAL"

        record["prototype_result"] = result
        results.append(record)

fieldnames = list(results[0].keys())

with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(results)

print("Virtual prototype simulation completed.")
print("Input file:", input_file)
print("Output file:", output_file)
print("Total records processed:", len(results))
print("Output saved as:", output_file)
