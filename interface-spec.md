# INTERFACE SPECIFICATION

## Project: Sensor Monitor (Simulated)

### 1. Project Overview

The Sensor Monitor is a simulated sensor monitoring system developed as part of an Embedded Systems Internship assignment.

The purpose of this project is to define virtual sensor interfaces and process sensor readings using the supplied practice dataset.

The system includes three types of virtual sensors:

- Voltage sensor
- Current sensor
- Temperature sensor

The input data is provided through a CSV file named `practice-data.csv`. The system will read the supplied sensor records, identify the sensor types, process the numerical readings and their corresponding thresholds, and generate an identifiable output.

This project uses fictional practice data and does not involve physical sensors or real-world client information.

### 2. Scope of the Project

The scope of this project is to develop a simulated sensor monitoring system using the supplied practice dataset.

The system will perform the following operations:

- Read sensor records from the supplied CSV file.
- Identify voltage, current and temperature sensor readings.
- Associate appropriate measurement units with each sensor.
- Validate the input records and check for missing or invalid values.
- Compare sensor readings with their corresponding thresholds.
- Preserve the original status values provided in the dataset.
- Generate processed output containing sensor readings and comparison results.

The project does not include:

- Physical sensor connections or hardware implementation.
- Real-time sensor data acquisition.
- Actual control of electrical or industrial equipment.
- Connection to external databases or production systems.

The system is intended only for demonstration and learning using fictional practice data.

### 3. Virtual Sensor Definitions

The simulated sensor monitoring system consists of three virtual sensors: voltage, current and temperature.

Each virtual sensor represents a physical measurement category and processes numerical readings provided through the supplied CSV dataset.

The measurement units are assumed for this project because the original dataset does not explicitly specify them.

#### 3.1 Voltage Sensor

- Sensor name: Voltage
- Measurement: Electrical potential difference
- Unit: Volts (V)
- Input field: value
- Threshold field: threshold

#### 3.2 Current Sensor

- Sensor name: Current
- Measurement: Electric current
- Unit: Amperes (A)
- Input field: value
- Threshold field: threshold

#### 3.3 Temperature Sensor

- Sensor name: Temperature
- Measurement: Temperature
- Unit: Degrees Celsius (°C)
- Input field: value
- Threshold field: threshold

#### 3.4 Common Sensor Interface

All three virtual sensors use a common data structure consisting of:

- sample_id: Unique identification of the sensor record.
- timestamp: Date and time of the reading.
- sensor: Identifies the sensor type.
- value: Numerical sensor reading.
- threshold: Corresponding reference threshold.
- status: Original status provided in the dataset.

The system identifies the sensor type using the sensor field and associates the corresponding assumed measurement unit with the value and threshold fields.

### 4. Input Interface

The input interface is responsible for receiving sensor readings from the supplied practice dataset.

The system uses a CSV (Comma-Separated Values) file named `practice-data.csv` as its primary input source.

The CSV file contains structured sensor records, with each row representing one sensor reading.

#### 4.1 Input Specifications

- Input file: practice-data.csv
- File format: CSV
- Input method: Reading the CSV file using Python.
- Number of sensor types: Three (voltage, current and temperature).
- Number of records in the supplied dataset: 24.
- Data encoding: UTF-8 (to be verified during implementation).

#### 4.2 Input Data Fields

The input interface accepts the following fields:

1. sample_id - Unique identification of each sensor record.
2. timestamp - Date and time when the reading was recorded.
3. sensor - Identifies the type of sensor.
4. value - Numerical sensor reading.
5. threshold - Corresponding reference threshold.
6. status - Original status provided in the dataset.

#### 4.3 Input Processing

The Python program will:

- Open and read the supplied CSV file.
- Identify the column headings.
- Read individual sensor records.
- Identify the sensor type from the sensor field.
- Retrieve the corresponding value and threshold.
- Pass the records to the validation and processing stage.

The original input data will be preserved and will not be overwritten during processing.

### 5. Data Format Specification

The input dataset is stored in CSV format. Each row represents one sensor reading, and each column contains a specific type of information.

The dataset consists of six fields.

#### 5.1 Data Field Description

| Field Name | Data Type | Description |
|---|---|---|
| sample_id | String | Unique identification of each sample. |
| timestamp | Date and time | Date and time when the reading was recorded. |
| sensor | String | Identifies the sensor type. |
| value | Numeric | Actual sensor reading. |
| threshold | Numeric | Reference threshold for comparison. |
| status | String | Original status provided in the dataset. |

#### 5.2 Allowed Values

The system recognizes the following values:

- Sensor types: voltage, current, temperature.
- Status values: open, pending, closed.
- Value and threshold: Must contain valid numerical data.
- Timestamp: Must follow a valid date and time format.

#### 5.3 Data Validation Rules

The system will check the input data before processing it.

The following validation rules will be applied:

1. All six required columns must be present in the CSV file.
2. The sample_id field must not be empty.
3. The timestamp must contain a valid date and time.
4. The sensor field must contain one of the three supported sensor types.
5. The value and threshold fields must contain numerical values.
6. The status field must contain one of the supplied status values.

If a record contains missing or invalid information, the system should identify that record and report the validation issue instead of processing it as a valid reading.

### 6. Output Interface

The output interface is responsible for displaying and storing the processed sensor readings after input validation and threshold comparison.

The system will generate a new CSV file containing the original sensor information along with the calculated comparison results.

#### 6.1 Output Specifications

- Output file: `sensor-output.csv`
- File format: CSV
- Output method: Writing processed records using Python.
- Output content: Validated sensor readings and their comparison results.
- The original input file will remain unchanged.

#### 6.2 Output Data Fields

The generated output file will contain the following fields:

1. sample_id - Unique identification of the sensor record.
2. timestamp - Date and time of the sensor reading.
3. sensor - Type of sensor.
4. value - Actual sensor reading.
5. unit - Assumed measurement unit of the sensor.
6. threshold - Reference threshold value.
7. status - Original status provided in the input dataset.
8. comparison_result - Result obtained by comparing the sensor reading with its threshold.

#### 6.3 Threshold Comparison

The system compares the sensor reading with its corresponding threshold.

The comparison follows three conditions:

- If the sensor value is greater than the threshold, the result is `above`.
- If the sensor value is less than the threshold, the result is `below`.
- If the sensor value is equal to the threshold, the result is `equal`.

#### 6.4 Output Generation

After processing the records, the Python program will:

- Collect the validated sensor records.
- Compare each sensor value with its threshold.
- Determine the comparison result.
- Associate the appropriate measurement unit with each sensor.
- Preserve the original status field.
- Write the processed records into `sensor-output.csv`.

The generated output file will help identify sensor readings that are above, below or equal to their corresponding thresholds.

### 7. System Processing and Working Flow

The simulated sensor monitoring system follows a sequence of steps to read, validate, process and generate sensor data.

The working procedure is explained below.

#### Step 1: Input Data

The system receives sensor readings from the supplied `practice-data.csv` file.

#### Step 2: Reading Sensor Records

The Python program opens the CSV file and reads the column headings and individual sensor records.

#### Step 3: Data Validation

The program checks whether the required fields are present and whether the sensor readings, thresholds and other fields contain valid information.

#### Step 4: Sensor Identification

The system identifies the sensor type using the sensor field. It recognizes voltage, current and temperature sensors.

#### Step 5: Threshold Comparison

The program compares each sensor reading with its corresponding threshold and determines whether the reading is above, below or equal to the threshold.

#### Step 6: Output Generation

After processing the records, the program writes the results into a separate CSV file named `sensor-output.csv`.

#### Step 7: Result Verification

The generated output is checked to ensure that the processed records contain the expected information and comparison results.

The above steps describe the complete working procedure of the simulated sensor monitoring system.

### 8. Assumptions and Limitations

#### 8.1 Assumptions

The following assumptions are considered while developing the simulated sensor monitoring system:

1. The supplied practice dataset contains fictional sensor readings.
2. The system supports three sensor types: voltage, current and temperature.
3. The measurement units are assumed to be volts (V), amperes (A) and degrees Celsius (°C), respectively.
4. The `value` and `threshold` fields represent numerical values.
5. The original status values are preserved without modification.
6. Threshold comparison is performed independently of the original status field.
7. The input dataset is provided in CSV format.

#### 8.2 Limitations

The system has the following limitations:

1. It does not use physical sensors or hardware components.
2. It does not collect real-time sensor readings.
3. It processes only the records available in the supplied CSV file.
4. It does not control or operate any external electrical equipment.
5. It does not connect to external databases or cloud platforms.
6. The assumed measurement units and thresholds are used only for simulation and demonstration.
7. The system does not determine whether a sensor reading is physically safe because actual operating limits are not provided.

The project is developed for learning, testing and demonstrating basic sensor data processing using Python.

### 9. Tools and Technologies Used

The simulated sensor monitoring system is developed using software tools and technologies.

The following tools and technologies are used:

| Tool / Technology | Purpose |
|---|---|
| Python | Programming language used to develop the sensor monitoring system. |
| Visual Studio Code | Code editor used to write and manage the Python program. |
| CSV | File format used to store input sensor records and generated output. |
| Python CSV Module | Used to read and write CSV files. |
| Windows Operating System | Development and execution environment. |

#### 9.1 Programming Language

Python is used to implement the simulated sensor monitoring system because it provides simple syntax and built-in support for file handling and data processing.

#### 9.2 Development Environment

Visual Studio Code is used to write, edit and execute the Python program.

#### 9.3 File Handling

The CSV format is used to store structured sensor records. Python's built-in CSV module is used to read the input file and generate the processed output file.

### 10. Error Handling

Error handling is used to identify and manage invalid or missing information in the input dataset.

The system checks the input records before performing sensor data processing.

#### 10.1 Types of Errors

The system considers the following input errors:

1. **Missing Fields:** Occurs when one or more required columns are missing from the CSV file.
2. **Empty Values:** Occurs when a required field does not contain any data.
3. **Invalid Sensor Type:** Occurs when the sensor field contains an unsupported sensor name.
4. **Invalid Numerical Data:** Occurs when the value or threshold field contains non-numerical data.
5. **Invalid Timestamp:** Occurs when the timestamp does not contain a valid date and time.
6. **Invalid Status:** Occurs when the status field contains a value other than the supported status values.

#### 10.2 Error Handling Procedure

When an error is detected:

- The program identifies the affected record.
- It reports the type of error found.
- It avoids treating an invalid record as a valid sensor reading.
- It continues processing other records when possible.
- It provides information about the detected errors.

#### 10.3 Expected Behaviour

The system should process valid records and identify invalid records separately.

This helps improve the reliability of the sensor monitoring system and makes it easier to identify problems in the input dataset.