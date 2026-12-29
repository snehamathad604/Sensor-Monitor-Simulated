# Task 4 – Virtual Sensor Monitoring Prototype Documentation

## 1. Overview
This task documents a virtual sensor monitoring prototype using Python and simulated sensor data. It demonstrates the logical flow of sensor readings from an input CSV file through a Python processing unit to an output CSV file.

## 2. Objective
- Document the virtual system architecture and logical connections.
- Demonstrate the processing of simulated sensor readings.
- Validate threshold-based monitoring logic.
- Identify the limitations of the virtual prototype.

## 3. Input and Output
- **Input:** `practice-data.csv`
- **Output:** `prototype-output.csv`
- **Processing program:** `prototype_simulator.py`
- **Validation program:** `prototype_test.py`

## 4. Virtual Wiring
The virtual wiring diagram represents logical data flow between simulated sensors, the input dataset, Python processing, threshold comparison and output generation. It does not represent physical electrical wiring or hardware pin connections.

## 5. Validation
Three synthetic test cases were executed:
- Voltage: 40 against threshold 50 – NORMAL.
- Current: 75 against threshold 50 – ALERT.
- Temperature: 60 against threshold 60 – NORMAL.

All three test cases passed.

## 6. Execution Instructions
Install Python 3 if it is not already installed.

Run the original dataset simulation:

```bash
py prototype_simulator.py
```

Run the validation tests:

```bash
py prototype_test.py
```

The simulation generates `prototype-output.csv`.

## 7. Assumptions and Limitations
- Sensor readings are simulated and supplied through a CSV file.
- Threshold values are used for demonstration.
- No physical sensors, Arduino, microcontroller, or electrical wiring are used.
- The prototype does not perform real-time data acquisition or hardware control.
- Results depend on the input dataset and configured thresholds.

## 8. Evidence
The `evidence` folder contains:
- Virtual wiring diagram.
- Prototype validation screenshot.
- Original-to-output simulation screenshot.

## 9. Conclusion
The virtual prototype demonstrates the logical operation of a sensor monitoring system using simulated data and Python. It documents the data flow, validates threshold comparison logic, and explains the limitations of a system that has not been physically deployed.
