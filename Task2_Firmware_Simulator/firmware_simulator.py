import csv

# Input and output files
input_file = "practice-data.csv"
output_file = "firmware-output.csv"

# Allowed sensor types
valid_sensors = ["voltage", "current", "temperature"]

# Sensor units
sensor_units = {
    "voltage": "V",
    "current": "A",
    "temperature": "°C"
}

# Firmware state counters
normal_count = 0
alert_count = 0

# Store simulated readings
simulated_records = []

# Simulated sensor reading
with open(input_file, "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for record in reader:

        sensor_type = record["sensor"]
        sensor_value = float(record["value"])
        threshold = float(record["threshold"])

        # Compare sensor reading with threshold
        if sensor_value > threshold:
            firmware_state = "ALERT"
            alert_count += 1

        else:
            firmware_state = "NORMAL"
            normal_count += 1

        simulated_record = {
            "sample_id": record["sample_id"],
            "timestamp": record["timestamp"],
            "sensor": sensor_type,
            "value": sensor_value,
            "unit": sensor_units[sensor_type],
            "threshold": threshold,
            "status": record["status"],
            "firmware_state": firmware_state
        }

        simulated_records.append(simulated_record)

    # Display firmware state
        print("Sensor:", sensor_type)
        print("Reading:", sensor_value)
        print("Threshold:", threshold)
        print("Firmware State:", firmware_state)
        print("----------------------")


# Save simulated firmware results
output_fields = [
    "sample_id",
    "timestamp",
    "sensor",
    "value",
    "unit",
    "threshold",
    "status",
    "firmware_state"
]

with open(output_file, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(file, fieldnames=output_fields)

    writer.writeheader()
    writer.writerows(simulated_records)

print("\nFirmware simulation completed.")
print("Output file created:", output_file)

# Display firmware simulation summary
print("\nFIRMWARE SIMULATION SUMMARY")
print("----------------------------")

print("Total sensor readings:", len(simulated_records))
print("Normal states:", normal_count)
print("Alert states:", alert_count)