# Task 4 – Prototype Validation Report

## 1. Objective

To validate the logical operation of the virtual sensor-monitoring prototype using synthetic sensor readings.

## 2. Validation Test Cases

| Test Case | Sensor | Input Value | Threshold | Expected Result | Observed Result | Status |
|---|---|---:|---:|---|---|---|
| TEST-001 | Voltage | 40 | 50 | NORMAL | NORMAL | PASS |
| TEST-002 | Current | 75 | 50 | ALERT | ALERT | PASS |
| TEST-003 | Temperature | 60 | 60 | NORMAL | NORMAL | PASS |

## 3. Test Case Explanation

### TEST-001: Normal Reading
- Sensor: Voltage
- Input value: 40
- Threshold: 50
- Expected result: NORMAL
- Observed result: NORMAL

The voltage reading is below the threshold, so the system classifies it as NORMAL.

### TEST-002: Alert Reading
- Sensor: Current
- Input value: 75
- Threshold: 50
- Expected result: ALERT
- Observed result: ALERT

The current reading exceeds the threshold, so the system classifies it as ALERT.

### TEST-003: Reading Equal to Threshold
- Sensor: Temperature
- Input value: 60
- Threshold: 60
- Expected result: NORMAL
- Observed result: NORMAL

The temperature reading is equal to the threshold. According to the implemented logic, it is classified as NORMAL.

## 4. Validation Summary

- Total test cases: 3
- Passed: 3
- Failed: 0

All three synthetic validation cases produced the expected results.

## 5. Evidence

Screenshots of the validation test cases and their observed results are maintained in the evidence folder.

## 6. Assumptions and Limitations

- All test values are fictional synthetic examples.
- The tests validate software-based threshold logic only.
- No physical sensors or microcontrollers are connected.
- The results do not establish actual hardware performance or safety.
