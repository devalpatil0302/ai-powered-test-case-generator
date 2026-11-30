
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="AI Test Case Generator",
    page_icon="🧪",
    layout="wide"
)

st.title("🧪 AI-Powered Test Case Generator")
st.write("Generate software test cases from application requirements.")

requirement = st.text_area(
    "Enter your application requirement:",
    placeholder="Example: As a user, I want to log in using my email and password."
)

if st.button("Generate Test Cases"):

    if not requirement.strip():
        st.warning("Please enter an application requirement.")

    else:
        text = requirement.lower()

        if "reset" in text:
            test_cases = [
                ["TC1", "Reset password using registered email",
                 "Valid registered email",
                 "Password reset link should be sent", "High"],
                ["TC2", "Reset password using unregistered email",
                 "Unregistered email",
                 "Appropriate response should be displayed", "High"],
                ["TC3", "Submit reset request with blank email",
                 "Blank email",
                 "Required field validation should appear", "High"],
                ["TC4", "Enter invalid email format",
                 "abc123",
                 "Invalid email message should appear", "Medium"],
                ["TC5", "Submit multiple reset requests",
                 "Repeated reset requests",
                 "System should handle repeated requests safely", "Medium"]
            ]

        elif "login" in text:
            test_cases = [
                ["TC1", "Login with valid credentials",
                 "Valid email and password",
                 "User should log in successfully", "High"],
                ["TC2", "Login with invalid password",
                 "Valid email and wrong password",
                 "Error message should appear", "High"],
                ["TC3", "Login with blank fields",
                 "Blank email and password",
                 "Required field validation should appear", "High"],
                ["TC4", "Login with invalid email format",
                 "abc123 and password",
                 "Email validation should appear", "Medium"],
                ["TC5", "Login with locked account",
                 "Credentials of locked account",
                 "Access should be restricted", "High"]
            ]

        else:
            test_cases = [
                ["TC1", "Verify functionality with valid input",
                 "Valid input", "Feature should work successfully", "High"],
                ["TC2", "Verify functionality with invalid input",
                 "Invalid input", "Appropriate error should appear", "High"],
                ["TC3", "Verify mandatory field validation",
                 "Blank input", "Validation message should appear", "High"]
            ]

        df = pd.DataFrame(
            test_cases,
            columns=[
                "Test Case ID",
                "Scenario",
                "Test Data",
                "Expected Result",
                "Priority"
            ]
        )

        st.success("Test cases generated successfully!")

        st.subheader("Generated Test Cases")
        st.dataframe(df, use_container_width=True)

        csv_data = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Test Cases as CSV",
            data=csv_data,
            file_name="generated_test_cases.csv",
            mime="text/csv"
        )

        st.caption(
            "Note: This version uses predefined rules. "
            "AI model integration will be added in a later step."
        )
