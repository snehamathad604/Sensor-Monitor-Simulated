
import csv

input_file = "practice-data.csv"
output_file = "sensor-output.csv"

valid_sensors = ["voltage", "current", "temperature"]
valid_statuses = ["open", "pending", "closed"]

sensor_units = {
    "voltage": "V",
    "current": "A",
    "temperature": "°C"
}

required_fields = [
    "sample_id",
    "timestamp",
    "sensor",
    "value",
    "threshold",
    "status"
]

valid_count = 0
invalid_count = 0

# Sensor counters
sensor_count = {
    "voltage": 0,
    "current": 0,
    "temperature": 0
}

# Comparison counters
comparison_count = {
    "above": 0,
    "below": 0,
    "equal": 0
}

# Store processed records
processed_records = []

with open(input_file, "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    if not reader.fieldnames or not all(
        field in reader.fieldnames for field in required_fields
    ):
        print("Error: Missing required CSV columns.")

    else:
        for record in reader:

            errors = []

            for field in required_fields:
                if not record[field] or not record[field].strip():
                    errors.append(field + " is empty")

            sensor_type = record["sensor"].strip()

            if sensor_type not in valid_sensors:
                errors.append("Invalid sensor type")

            try:
                value = float(record["value"])
            except ValueError:
                errors.append("Invalid sensor value")
                value = 0

            try:
                threshold = float(record["threshold"])
            except ValueError:
                errors.append("Invalid threshold")
                threshold = 0

            if record["status"].strip() not in valid_statuses:
                errors.append("Invalid status")

            if errors:
                invalid_count += 1
                print(record["sample_id"], ":", errors)

            else:
                valid_count += 1

                unit = sensor_units[sensor_type]

                if value > threshold:
                    result = "above"
                elif value < threshold:
                    result = "below"
                else:
                    result = "equal"

                sensor_count[sensor_type] += 1
                comparison_count[result] += 1

                processed_record = {
                    "sample_id": record["sample_id"],
                    "timestamp": record["timestamp"],
                    "sensor": sensor_type,
                    "value": value,
                    "unit": unit,
                    "threshold": threshold,
                    "status": record["status"],
                    "comparison_result": result
                }

                processed_records.append(processed_record)

# Write processed records into output CSV
output_fields = [
    "sample_id",
    "timestamp",
    "sensor",
    "value",
    "unit",
    "threshold",
    "status",
    "comparison_result"
]

with open(output_file, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(file, fieldnames=output_fields)

    writer.writeheader()
    writer.writerows(processed_records)

print("\nPROCESSING SUMMARY")
print("------------------")
print("Valid records:", valid_count)
print("Invalid records:", invalid_count)
print("Output file created:", output_file)

print("\nSENSOR SUMMARY")
print("------------------")

for sensor, count in sensor_count.items():
    print(sensor, ":", count)

print("\nTHRESHOLD SUMMARY")
print("------------------")

for result, count in comparison_count.items():
    print(result, ":", count)

print("\nTotal valid records:", valid_count)