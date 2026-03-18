import streamlit as st
import requests

# n8n Webhook URL
# WEBHOOK_URL = "http://localhost:5678/webhook-test/c52eada4-e941-46b8-a784-98582f9d08fc"
WEBHOOK_URL = "http://localhost:5678/webhook/c52eada4-e941-46b8-a784-98582f9d08fc"

# Streamlit app
st.title("Social Media Post Generator")

# Input fields
post_name = st.text_input("Post Name", placeholder="Enter the name of the post")
platform = st.selectbox("Select Platform", ["Instagram", "LinkedIn", "Facebook"])

# Button to trigger the webhook
if st.button("Generate Post"):
    if not post_name:
        st.error("Post Name is required!")
    else:
        payload = {
            "post_name": post_name,
            "platform": platform
        }

        # Show loader while processing
        with st.spinner("Generating your post..."):
            try:
                response = requests.get(WEBHOOK_URL, json=payload)
                if response.status_code == 200:
                    response_data = response.json()
                    output_data = response_data["output"]

                    # Extract and validate data
                    post_title = output_data.get("post_name", "").strip()
                    post_content = output_data.get("post_content", "").strip()
                    hashtags = output_data.get("Hashtags", [])

                    if not post_title or not post_content:
                        st.warning("Post could not be generated. please rerun.")
                    else:
                        # Display the results
                        st.success(f"Post generated successfully for {platform}!")
                        st.subheader("Generated Post")
                        st.write(f"**Title:** {post_title}")
                        st.write(f"**Content:** {post_content}")
                        if hashtags:
                            st.write("**Hashtags:**")
                            st.write(", ".join(hashtags))
                        else:
                            st.write("No hashtags provided.")
                else:
                    st.error(f"Failed to generate post: {response.text}")
            except Exception as e:
                st.error(f"An error occurred: {e}")
                st.code(str(e))
