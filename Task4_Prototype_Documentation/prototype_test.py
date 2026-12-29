# Task 4 - Virtual Prototype Validation

test_cases = [
    {
        "test_id": "TEST-001",
        "sensor": "Voltage",
        "value": 40,
        "threshold": 50,
        "expected": "NORMAL"
    },
    {
        "test_id": "TEST-002",
        "sensor": "Current",
        "value": 75,
        "threshold": 50,
        "expected": "ALERT"
    },
    {
        "test_id": "TEST-003",
        "sensor": "Temperature",
        "value": 60,
        "threshold": 60,
        "expected": "NORMAL"
    }
]

passed = 0
failed = 0

print("VIRTUAL PROTOTYPE VALIDATION")
print("----------------------------")

for test in test_cases:

    if test["value"] > test["threshold"]:
        observed = "ALERT"
    else:
        observed = "NORMAL"

    if observed == test["expected"]:
        result = "PASS"
        passed += 1
    else:
        result = "FAIL"
        failed += 1

    print("Test ID:", test["test_id"])
    print("Sensor:", test["sensor"])
    print("Value:", test["value"])
    print("Threshold:", test["threshold"])
    print("Expected:", test["expected"])
    print("Observed:", observed)
    print("Result:", result)
    print("----------------------------")

print("Total test cases:", len(test_cases))
print("Passed:", passed)
print("Failed:", failed)
