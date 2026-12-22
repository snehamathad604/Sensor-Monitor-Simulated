# Sensor Monitor (Simulated)

## 1. Project Description

This project implements a simulated sensor monitoring system using Python.

It reads fictional sensor records from a CSV file, validates the records, identifies sensor types, compares sensor values with their thresholds, and generates an output CSV file.

## 2. Sensors Supported

- Voltage (V)
- Current (A)
- Temperature (°C)

## 3. Tools Used

- Python 3
- Visual Studio Code
- CSV files
- Python CSV module

## 4. Project Files

- practice-data.csv – Input sensor dataset.
- sensor_monitor.py – Main Python program.
- sensor-output.csv – Processed output.
- validation-test-data.csv – Invalid test records.
- validation-test-output.csv – Validation test output.
- interface-spec.md – Interface specification.
- validation-report.md – Validation test report.
- evidence – Validation screenshots.

## 5. How to Run

1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Execute:

   py sensor_monitor.py

5. Check the generated sensor-output.csv file.

## 6. Validation

Three invalid test cases were performed:

- Invalid sensor type.
- Invalid sensor value.
- Invalid status.

The program identified the invalid records and displayed appropriate error messages.

## 7. Assumptions and Limitations

- The dataset contains fictional practice records.
- Sensor units are assumed.
- The system processes CSV files only.
- This is a simulated monitoring system, not a real hardware implementation.