import streamlit as st
import requests

st.title("User Dashboard")

# Input from user
user_id = st.number_input(
    "Enter User ID",
    min_value=1,
    step=1
)

# Button to call API
if st.button("Get User Dashboard"):
    url = f"http://127.0.0.1:8000/dashboard/{user_id}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        if data:
            st.success("Data fetched successfully")
            st.table(data)
        else:
            st.warning("No data found for this user")
    else:
        st.error("Error while calling API")
