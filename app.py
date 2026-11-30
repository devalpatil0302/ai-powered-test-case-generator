
import csv

print("AI-Powered Test Case Generator")

requirement = input("\nEnter application requirement: ")

if "reset" in requirement.lower():

    test_cases = [
        {
            "scenario": "Reset password using registered email",
            "test_data": "Valid registered email",
            "expected_result": "Password reset link should be sent",
            "priority": "High"
        },
        {
            "scenario": "Reset password using unregistered email",
            "test_data": "Unregistered email",
            "expected_result": "Appropriate response should be displayed",
            "priority": "High"
        },
        {
            "scenario": "Submit password reset with blank email",
            "test_data": "Blank email",
            "expected_result": "Required field validation should appear",
            "priority": "High"
        },
        {
            "scenario": "Enter invalid email format",
            "test_data": "abc123",
            "expected_result": "Invalid email message should appear",
            "priority": "Medium"
        },
        {
            "scenario": "Submit multiple reset requests",
            "test_data": "Repeated reset requests",
            "expected_result": "System should handle repeated requests safely",
            "priority": "Medium"
        }
    ]

elif "login" in requirement.lower():

    test_cases = [
        {
            "scenario": "Login with valid credentials",
            "test_data": "Valid email and password",
            "expected_result": "User should log in successfully",
            "priority": "High"
        },
        {
            "scenario": "Login with invalid password",
            "test_data": "Valid email and wrong password",
            "expected_result": "Error message should appear",
            "priority": "High"
        },
        {
            "scenario": "Login with blank fields",
            "test_data": "Blank email and password",
            "expected_result": "Required field validation should appear",
            "priority": "High"
        },
        {
            "scenario": "Login with invalid email format",
            "test_data": "abc123 and password",
            "expected_result": "Email validation should appear",
            "priority": "Medium"
        },
        {
            "scenario": "Login with locked account",
            "test_data": "Credentials of locked account",
            "expected_result": "Access should be restricted",
            "priority": "High"
        }
    ]

else:

    test_cases = [
        {
            "scenario": "Verify functionality with valid input",
            "test_data": "Valid input",
            "expected_result": "Feature should work successfully",
            "priority": "High"
        },
        {
            "scenario": "Verify functionality with invalid input",
            "test_data": "Invalid input",
            "expected_result": "Appropriate error should appear",
            "priority": "High"
        },
        {
            "scenario": "Verify mandatory field validation",
            "test_data": "Blank input",
            "expected_result": "Validation message should appear",
            "priority": "High"
        }
    ]

for number, test_case in enumerate(test_cases, start=1):
    test_case["test_case_id"] = f"TC{number}"

print("\nGenerated Test Cases:")

for test_case in test_cases:
    print(test_case)

with open("test_cases.csv", "w", newline="", encoding="utf-8") as file:
    fieldnames = [
        "test_case_id",
        "scenario",
        "test_data",
        "expected_result",
        "priority"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(test_cases)

print("\nTest cases exported successfully!")
