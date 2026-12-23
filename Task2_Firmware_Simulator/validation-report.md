# Firmware Simulator – Validation Report

## 1. Test Objective

To verify that the simulated firmware correctly compares sensor readings with their thresholds and generates the appropriate firmware state.

## 2. Validation Test Cases

| Test ID | Test Input | Expected Result | Observed Result | Status |
|---|---|---|---|---|
| TEST-001 | Voltage: 40, Threshold: 50 | NORMAL | NORMAL | Pass |
| TEST-002 | Current: 75, Threshold: 50 | ALERT | ALERT | Pass |
| TEST-003 | Temperature: 60, Threshold: 60 | NORMAL | NORMAL | Pass |

## 3. Test Summary

- Total test cases: 3
- Passed: 3
- Failed: 0

## 4. Evidence

Screenshot: `evidence/firmware-validation.png`

## 5. Conclusion

All three validation cases produced the expected firmware states. The simulator correctly handles readings below, above, and equal to their configured thresholds.