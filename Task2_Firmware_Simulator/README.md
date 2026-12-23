# Task 2 – Simulated Sensor Firmware

## 1. Project Overview

This project implements a Python-based simulated sensor firmware system. It imitates the basic behaviour of a microcontroller by reading sensor values, comparing them with predefined thresholds, and generating firmware states.

This is a fictional practice project using synthetic sensor data. No physical sensors or hardware are connected.

## 2. Objective

To implement simulated sensor reading and threshold-based state logic for voltage, current, and temperature sensors.

## 3. Input Data

The simulator uses the supplied `practice-data.csv` file.

The input contains:
- Voltage readings
- Current readings
- Temperature readings
- Threshold values
- Original sensor status values

An additional synthetic test file, `firmware-test-data.csv`, is used for validation.

## 4. Firmware Logic

The simulator follows these rules:

- If the sensor reading is greater than the threshold, the firmware state is `ALERT`.
- If the sensor reading is less than or equal to the threshold, the firmware state is `NORMAL`.

The original status field is preserved separately from the generated firmware state.

## 5. Tools and Technologies

- Python
- Visual Studio Code
- CSV files
- Python CSV module

## 6. Project Workflow

1. Read sensor records from the input CSV file.
2. Convert sensor readings and thresholds into numeric values.
3. Compare each reading with its threshold.
4. Generate `NORMAL` or `ALERT` firmware states.
5. Store processed records in an output CSV file.
6. Display a summary of the simulation.

## 7. Output

The simulator generates `firmware-output.csv`, containing the original sensor information and the generated firmware state.

Expected result for the supplied 24 records:
- Total readings: 24
- NORMAL states: 11
- ALERT states: 13

## 8. Validation

Three validation cases were performed:

| Test ID | Condition | Expected State | Observed State |
|---|---|---|---|
| TEST-001 | Reading below threshold | NORMAL | NORMAL |
| TEST-002 | Reading above threshold | ALERT | ALERT |
| TEST-003 | Reading equal to threshold | NORMAL | NORMAL |

All three test cases produced the expected results.

Validation evidence is available in the `evidence` folder.

## 9. Setup and Execution

**Requirement:** Python 3 installed.

Keep the input CSV and Python script in the same folder.

Run the simulator using:

```bash
py firmware_simulator.py
```

The output CSV file is generated automatically.

## 10. Assumptions and Limitations

- All sensor readings are simulated using the supplied practice dataset.
- Sensor units are assumed to be V, A, and °C.
- Threshold comparisons use the numeric values provided in the dataset.
- `NORMAL` and `ALERT` are generated firmware states.
- No physical microcontroller or sensors are connected.
- Real-time hardware communication and physical safety control are not implemented.

## 11. Project Structure

```text
Task2_Firmware_Simulator/
│
├── practice-data.csv
├── firmware-test-data.csv
├── firmware_simulator.py
├── firmware-output.csv
├── validation-report.md
├── README.md
│
└── evidence/
    └── firmware-validation.png
```
