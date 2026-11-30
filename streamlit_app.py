
import streamlit as st
import pandas as pd
import json
from google import genai

st.set_page_config(
    page_title="AI Test Case Generator",
    page_icon="🧪",
    layout="wide"
)

st.title("🧪 AI-Powered Test Case Generator")
st.write("Generate software test cases from requirements using Gemini AI.")

requirement = st.text_area(
    "Enter your application requirement:",
    placeholder="Example: As a user, I want to log in using my email and password.",
    height=120
)

if st.button("Generate AI Test Cases", type="primary"):

    if not requirement.strip():
        st.warning("Please enter an application requirement.")

    else:
        try:
            api_key = st.secrets["GEMINI_API_KEY"]
            client = genai.Client(api_key=api_key)

            prompt = f"""
You are an experienced Senior QA Engineer.

Analyze this software requirement:
{requirement}

Generate 10 relevant test cases covering positive, negative,
boundary and validation scenarios.

Each test case must contain:
- test_case_id
- scenario_type
- scenario
- test_data
- expected_result
- priority (High, Medium or Low)

Make the test cases specific to the requirement.
Do not invent unspecified application behavior.
Mention assumptions where necessary.
"""

            schema = {
                "type": "OBJECT",
                "properties": {
                    "test_cases": {
                        "type": "ARRAY",
                        "items": {
                            "type": "OBJECT",
                            "properties": {
                                "test_case_id": {"type": "STRING"},
                                "scenario_type": {"type": "STRING"},
                                "scenario": {"type": "STRING"},
                                "test_data": {"type": "STRING"},
                                "expected_result": {"type": "STRING"},
                                "priority": {
                                    "type": "STRING",
                                    "enum": ["High", "Medium", "Low"]
                                }
                            },
                            "required": [
                                "test_case_id",
                                "scenario_type",
                                "scenario",
                                "test_data",
                                "expected_result",
                                "priority"
                            ]
                        }
                    }
                },
                "required": ["test_cases"]
            }

            with st.spinner("Gemini AI is generating test cases..."):
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt,
                    config={
                        "response_mime_type": "application/json",
                        "response_schema": schema,
                        "temperature": 0.2
                    }
                )

            result = json.loads(response.text)
            test_cases = result["test_cases"]

            if not test_cases:
                st.warning("No test cases generated. Try another requirement.")
            else:
                df = pd.DataFrame(test_cases)

                st.success(
                    f"Successfully generated {len(df)} AI test cases!"
                )

                st.subheader("Generated Test Cases")
                st.dataframe(df, use_container_width=True)

                csv_data = df.to_csv(index=False).encode("utf-8")

                st.download_button(
                    label="Download Test Cases as CSV",
                    data=csv_data,
                    file_name="AI_generated_test_cases.csv",
                    mime="text/csv"
                )

                st.info(
                    "AI-generated test cases are suggestions. "
                    "Review them before using them in a test cycle."
                )

        except KeyError:
            st.error("Gemini API key not found. Check your secrets.toml file.")

        except Exception as e:
            st.error(f"Something went wrong: {e}")
