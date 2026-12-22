# VALIDATION TEST REPORT

## Project: Sensor Monitor (Simulated)

### 1. Introduction

This report describes the validation tests performed on the simulated sensor monitoring system.

The purpose of testing is to verify whether the Python program can identify invalid sensor information and handle incorrect input records.

### 2. Validation Test Cases

#### Test Case 1: Invalid Sensor Type

- **Test ID:** TEST-001
- **Input:** Sensor type = pressure
- **Expected Result:** The program should identify an unsupported sensor type.
- **Observed Result:** The program displayed "Invalid sensor type".
- **Test Result:** Passed.

#### Test Case 2: Invalid Numerical Value

- **Test ID:** TEST-002
- **Input:** Sensor value = abc
- **Expected Result:** The program should identify a non-numerical sensor value.
- **Observed Result:** The program displayed "Invalid sensor value".
- **Test Result:** Passed.

#### Test Case 3: Invalid Status

- **Test ID:** TEST-003
- **Input:** Status = unknown
- **Expected Result:** The program should identify an unsupported status value.
- **Observed Result:** The program displayed "Invalid status".
- **Test Result:** Passed.

### 3. Test Summary

| Test Case | Expected Behaviour | Observed Behaviour | Result |
|---|---|---|---|
| TEST-001 | Identify invalid sensor | Invalid sensor type detected | Passed |
| TEST-002 | Identify invalid value | Invalid sensor value detected | Passed |
| TEST-003 | Identify invalid status | Invalid status detected | Passed |

### 4. Conclusion

All three executed validation test cases produced the expected error messages.

The testing confirms that the program can identify unsupported sensor types, invalid numerical readings and unsupported status values.

The validation tests were performed using a separate synthetic test dataset to preserve the original practice dataset.