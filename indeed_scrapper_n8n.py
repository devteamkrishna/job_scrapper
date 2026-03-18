import streamlit as st
import requests
import pandas as pd

# Webhook URL
WEBHOOK_URL = "http://localhost:5678/webhook/c3b1ac4a-12bb-42ec-b658-39c868179b10"

# Streamlit UI
st.title("📄 Indeed Jobs Scraper")

# Input fields
job_title = st.text_input("Job Title", placeholder="Enter the job title")
location = st.text_input("Location", placeholder="Enter the location")

# Button to trigger search
if st.button("Search Jobs"):
    if not job_title:
        st.error("❌ Job title is required!")
    else:
        payload = {
            "query": job_title,
            "loaction": location
        }

        with st.spinner("🔍 Searching for jobs..."):
            try:
                response = requests.get(WEBHOOK_URL, json=payload)

                if response.status_code == 200:
                    response_data = response.json()

                    try:
                        job_list = response_data[0]["output"]  # Directly get the parsed list

                        if job_list:
                            df = pd.DataFrame(job_list)
                            df.rename(columns={
                                "title": "Job Title",
                                "company": "Company",
                                "location": "Location",
                                "date_posted": "Posted"
                            }, inplace=True)

                            st.success(f"✅ Found {len(df)} jobs.")
                            st.dataframe(df)
                        else:
                            st.warning("⚠️ No jobs found.")

                    except Exception as parse_error:
                        st.error("❌ Failed to process the job listings.")
                        st.code(str(parse_error))
                        st.json(response_data)

                else:
                    st.error(f"❌ Failed to fetch data: {response.status_code}")
                    st.text(response.text)

            except Exception as e:
                st.error("❌ A network or server error occurred.")
                st.code(str(e))
