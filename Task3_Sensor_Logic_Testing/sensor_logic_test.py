import csv

input_file = "practice-data.csv"
output_file = "test-results.csv"

# Assumed acceptable ranges for synthetic testing
sensor_ranges = {
    "voltage": (0, 50),
    "current": (0, 100),
    "temperature": (0, 100)
}

test_results = []

missing_count = 0
out_of_range_count = 0
valid_count = 0

with open(input_file, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for record in reader:
        sensor = record["sensor"].strip().lower()
        value_text = record["value"].strip()

        if value_text == "":
            result = "MISSING SAMPLE"
            missing_count += 1

        else:
            value = float(value_text)
            minimum, maximum = sensor_ranges[sensor]

            if value < minimum or value > maximum:
                result = "OUT OF RANGE"
                out_of_range_count += 1
            else:
                result = "VALID"
                valid_count += 1

        test_results.append({
            "sample_id": record["sample_id"],
            "sensor": sensor,
            "value": value_text,
            "test_result": result
        })

# Save test results
with open(output_file, "w", newline="", encoding="utf-8") as file:
    fields = ["sample_id", "sensor", "value", "test_result"]
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(test_results)

print("SENSOR LOGIC TEST SUMMARY")
print("-------------------------")
print("Total samples:", len(test_results))
print("Valid samples:", valid_count)
print("Missing samples:", missing_count)
print("Out-of-range samples:", out_of_range_count)
print("Test results saved to:", output_file)