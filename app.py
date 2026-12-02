
import streamlit as st
import json
import pandas as pd

st.set_page_config(
    page_title="Instagram Profile Analyzer",
    page_icon="🔎",
    layout="centered"
)

st.title("🔎 Instagram Public Profile Analyzer")
st.caption("Public information research and profile documentation")

st.info(
    "Enter publicly available information only. "
    "This tool does not access private Instagram data."
)

st.header("1. Profile Information")

username = st.text_input("Instagram Username")
display_name = st.text_input("Display Name")
bio = st.text_area("Profile Bio")
profile_url = st.text_input("Public Profile URL")
picture_url = st.text_input("Public Profile Picture URL")

st.header("2. Account Details")

joined_date = st.text_input("Date Joined (if visible)")
account_type = st.selectbox(
    "Account Type",
    ["Unknown", "Public", "Private"]
)

followers = st.number_input(
    "Followers", min_value=0, step=1
)
following = st.number_input(
    "Following", min_value=0, step=1
)
posts = st.number_input(
    "Posts", min_value=0, step=1
)

st.header("3. Public History")

former_usernames = st.text_area(
    "Former Usernames (if publicly shown)",
    placeholder="Enter one username per line"
)

other_accounts = st.text_area(
    "Publicly Linked Social Accounts"
)

public_contact = st.text_area(
    "Contact Details Voluntarily Shared Publicly"
)

public_location = st.text_input(
    "Publicly Shared Location"
)

notes = st.text_area("Additional Research Notes")

if st.button("Generate Profile Report"):

    if not username.strip():
        st.error("Please enter an Instagram username.")

    else:
        report = {
            "username": username,
            "display_name": display_name,
            "bio": bio,
            "profile_url": profile_url,
            "picture_url": picture_url,
            "joined_date": joined_date,
            "account_type": account_type,
            "followers": followers,
            "following": following,
            "posts": posts,
            "former_usernames": former_usernames.splitlines(),
            "other_accounts": other_accounts.splitlines(),
            "public_contact": public_contact,
            "public_location": public_location,
            "notes": notes
        }

        st.success("Profile report generated!")

        st.subheader("Collected Information")
        st.json(report)

        json_data = json.dumps(
            report, indent=4, ensure_ascii=False
        )

        st.download_button(
            "Download JSON Report",
            json_data,
            file_name="instagram_report.json",
            mime="application/json"
        )

        csv_data = pd.DataFrame(
            [report]
        ).to_csv(index=False)

        st.download_button(
            "Download CSV Report",
            csv_data,
            file_name="instagram_report.csv",
            mime="text/csv"
        )
