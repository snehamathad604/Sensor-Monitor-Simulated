# Task 3 – Sensor Logic Testing

## Project Overview
This project tests simulated sensor-monitoring logic by identifying missing sensor values and out-of-range readings using fictional practice data.

## Objective
- Detect missing sensor samples.
- Identify sensor readings outside defined ranges.
- Verify the correctness of the test logic.
- Generate CSV test results.

## Tools Used
- Python 3
- Visual Studio Code
- CSV module

## Project Files
- `practice-data.csv` – Original supplied practice dataset.
- `sensor-test-data.csv` – Additional synthetic test dataset.
- `sensor_logic_test.py` – Python testing program.
- `test-results.csv` – Results from the original dataset.
- `synthetic-test-results.csv` – Results from synthetic test cases.
- `validation-report.md` – Validation details and observations.
- `evidence/` – Screenshots of test results.

## Testing Logic
1. Read sensor records from the CSV file.
2. Check whether the sensor value is missing.
3. Compare available values with the assumed sensor ranges.
4. Classify each record as VALID, MISSING SAMPLE, or OUT OF RANGE.
5. Save the results in an output CSV file.

## Assumed Testing Ranges

| Sensor | Minimum | Maximum |
|---|---:|---:|
| Voltage | 0 V | 50 V |
| Current | 0 A | 100 A |
| Temperature | 0 °C | 100 °C |

These ranges are illustrative software-testing limits, not verified hardware specifications.

## Execution Instructions
1. Install Python 3.
2. Open this project folder in VS Code.
3. Open the terminal.
4. Run:

`py sensor_logic_test.py`

5. View the generated CSV output.

Change the input and output filenames in the Python script when switching between the original and synthetic datasets.

## Validation Summary
- Original dataset: 24 records, 20 valid and 4 out-of-range.
- Synthetic dataset: 5 records, 2 valid, 1 missing and 2 out-of-range.
- All five synthetic validation cases passed.

## Limitations
- Uses fictional CSV data only.
- Does not connect to physical sensors.
- Does not perform real-time monitoring.
- Testing limits must be adjusted for actual hardware specifications.
