# Task 4 – Sensor Monitoring Prototype Documentation

## 1. Introduction

This project documents a virtual prototype of a sensor-monitoring system. The prototype demonstrates how voltage, current and temperature readings can be received, processed and monitored using software.

The project uses fictional practice data and Python-based simulation. No physical sensors, microcontroller boards or electrical wiring are deployed.

## 2. Objective

The main objectives are:

- To document the virtual architecture of a sensor-monitoring prototype.
- To explain the logical connections between simulated sensor inputs and the processing system.
- To demonstrate how sensor readings are processed and monitored.
- To identify system limitations and assumptions without physical deployment.

## 3. Virtual Wiring Architecture

The prototype follows a logical data-flow architecture:

```text
+---------------------------+
|     Simulated Sensors     |
|                           |
|  1. Voltage Sensor        |
|  2. Current Sensor        |
|  3. Temperature Sensor    |
+-------------+-------------+
              |
              | Simulated sensor readings
              v
+---------------------------+
|       Input Dataset       |
|      practice-data.csv    |
+-------------+-------------+
              |
              | CSV data reading
              v
+---------------------------+
|     Python Processing     |
|                           |
|  - Read sensor values     |
|  - Check input data       |
|  - Compare thresholds     |
|  - Determine sensor state |
+-------------+-------------+
              |
              | Processed results
              v
+---------------------------+
|       Output Dataset      |
|      sensor-output.csv    |
+-------------+-------------+
              |
              v
+---------------------------+
|     Monitoring Results    |
|                           |
|  - Sensor readings        |
|  - Threshold status       |
|  - Normal / Alert state   |
+---------------------------+
```

This diagram represents the virtual data flow and does not represent actual electrical wiring or physical pin connections.


## 4. Virtual Components and Logical Connections

The virtual prototype consists of the following components:

### 4.1 Voltage Sensor (Simulated)
- Represents the measurement of voltage values.
- Supplies simulated voltage readings through the input CSV file.
- The readings are processed by the Python program.

### 4.2 Current Sensor (Simulated)
- Represents the measurement of current values.
- Provides simulated current readings.
- The readings are checked against their corresponding threshold values.

### 4.3 Temperature Sensor (Simulated)
- Represents temperature measurement.
- Supplies simulated temperature values.
- The Python program processes the readings and determines their monitoring state.

### 4.4 Input Dataset
- The file `practice-data.csv` acts as the source of sensor readings.
- It contains sample ID, timestamp, sensor type, value, threshold and status.
- Python reads the dataset using the CSV module.

### 4.5 Python Processing Unit
- Acts as the virtual processing unit of the prototype.
- Reads the sensor values from the input dataset.
- Compares readings with their corresponding thresholds.
- Classifies readings as NORMAL or ALERT according to the implemented logic.

### 4.6 Output Dataset
- Stores the processed sensor information.
- Contains the sensor readings and their corresponding monitoring states.
- Allows the results to be reviewed without physical hardware.

## 5. Logical Connection Description

The virtual connections are established through software and data files rather than physical wires.

1. Simulated voltage, current and temperature readings are represented in the input dataset.
2. The Python program reads these values from the CSV file.
3. The processing logic compares each reading with its threshold.
4. The corresponding monitoring state is determined.
5. The processed information is saved in the output CSV file.

No GPIO pins, breadboard connections, power supply connections or physical communication interfaces are used in this prototype.

## 6. Working Principle of the Virtual Prototype

The virtual sensor-monitoring prototype works by processing simulated sensor readings using Python.

The working process is explained below:

1. **Input Generation:** Simulated voltage, current and temperature readings are provided through the `practice-data.csv` file.

2. **Data Reading:** The Python program reads the input CSV file and extracts the sensor type, reading value and threshold.

3. **Data Processing:** Each sensor reading is converted into a numerical value for processing.

4. **Threshold Comparison:** The program compares the sensor reading with its corresponding threshold.

5. **State Identification:** If the sensor reading exceeds the threshold, the monitoring state is classified as ALERT. Otherwise, it is classified as NORMAL.

6. **Output Generation:** The processed sensor readings and their monitoring states are stored in an output CSV file.

7. **Result Monitoring:** The generated output can be opened and reviewed to understand the sensor readings and their corresponding states.

## 7. Original-to-Output Workflow

The prototype follows this workflow:

**Original Input → Data Processing → Threshold Comparison → State Identification → Output Generation**

| Stage | Description |
|---|---|
| Input | practice-data.csv |
| Processing | Python sensor-monitoring program |
| Comparison | Sensor value compared with threshold |
| Classification | NORMAL or ALERT |
| Output | sensor-output.csv |

The original practice dataset is retained, while the processed results are generated separately. This allows the input and output to be compared without modifying the original data.

## 8. Assumptions

The following assumptions are considered while documenting the virtual prototype:

1. Voltage, current and temperature readings are simulated using the supplied practice dataset.
2. The CSV file represents the input from three different sensor types.
3. Each sensor reading has an associated threshold value.
4. A reading greater than its threshold is classified as ALERT.
5. A reading less than or equal to its threshold is classified as NORMAL.
6. The prototype uses Python for data processing.
7. All testing is performed using fictional practice data.

## 9. System Limitations

The prototype has the following limitations:

- No physical sensors are connected to the system.
- No Arduino or other microcontroller is deployed.
- No actual electrical wiring or breadboard connections are implemented.
- The prototype does not perform real-time sensor measurements.
- Sensor readings are obtained from CSV files rather than physical hardware.
- No wireless communication or hardware communication protocols are implemented.
- The system does not control physical devices or provide hardware safety protection.
- The accuracy of the results depends on the supplied input data and defined threshold values.

## 10. Future Improvements

The virtual prototype can be extended in the future by:

1. Connecting actual voltage, current and temperature sensors.
2. Integrating an Arduino or another microcontroller.
3. Implementing real-time sensor data acquisition.
4. Adding an LCD or graphical dashboard for displaying readings.
5. Introducing wireless communication for remote monitoring.
6. Adding appropriate hardware protection and calibration.

These improvements are proposed future developments and are not implemented in the current prototype.

## 11. Conclusion

The virtual sensor-monitoring prototype demonstrates the logical architecture and data flow of a sensor-monitoring system.

It explains how simulated sensor readings are provided, processed, compared with thresholds and stored as output.

The documentation describes the virtual connections, working principle, assumptions and limitations without requiring physical hardware deployment.
