# Task 3 – Sensor Logic Testing: Validation Report

## 1. Objective
To test the sensor-monitoring logic for missing samples and out-of-range sensor readings using fictional practice data.

## 2. Input Data
- `practice-data.csv`: Supplied practice dataset containing 24 records.
- `sensor-test-data.csv`: Additional synthetic dataset containing 5 records.

## 3. Validation Cases

| Test Case | Input Condition | Expected Result | Observed Result | Status |
|---|---|---|---|---|
| TEST-001 | Voltage = 12 | VALID | VALID | PASS |
| TEST-002 | Current value is missing | MISSING SAMPLE | MISSING SAMPLE | PASS |
| TEST-003 | Temperature = 105 | OUT OF RANGE | OUT OF RANGE | PASS |
| TEST-004 | Voltage = -5 | OUT OF RANGE | OUT OF RANGE | PASS |
| TEST-005 | Current = 75 | VALID | VALID | PASS |

## 4. Original Dataset Results
- Total samples: 24
- Valid samples: 20
- Missing samples: 0
- Out-of-range samples: 4

## 5. Synthetic Dataset Results
- Total samples: 5
- Valid samples: 2
- Missing samples: 1
- Out-of-range samples: 2

All five synthetic validation cases produced the expected results.

## 6. Assumptions
- Voltage range: 0–50 V.
- Current range: 0–100 A.
- Temperature range: 0–100 °C.
- These are illustrative software-testing limits, not verified hardware specifications.
- An empty sensor value is classified as a missing sample.

## 7. Limitations
- Testing uses fictional CSV data.
- No physical sensors or microcontrollers are connected.
- The program does not perform real-time sampling.
- The test limits must be adjusted according to actual hardware specifications before practical deployment.

## 8. Evidence
- `evidence/synthetic-test-results.png`: Synthetic test output.
- Original dataset results and terminal output should also be retained as evidence.