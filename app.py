import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="IPL Teams",
    page_icon="🏏",
    layout="centered"
)

# IPL Teams Data
teams = {
    "Chennai Super Kings (CSK)": {
        "Captain": "MS Dhoni",
        "Coach": "Stephen Fleming",
        "Trophies": 5
    },

    "Mumbai Indians (MI)": {
        "Captain": "Hardik Pandya",
        "Coach": "Mahela Jayawardene",
        "Trophies": 5
    },

    "Royal Challengers Bengaluru (RCB)": {
        "Captain": "Rajat Patidar",
        "Coach": "Andy Flower",
        "Trophies": 2
    },

    "Kolkata Knight Riders (KKR)": {
        "Captain": "Ajinkya Rahane",
        "Coach": "Chandrakant Pandit",
        "Trophies": 3
    },

    "Rajasthan Royals (RR)": {
        "Captain": "Sanju Samson",
        "Coach": "Rahul Dravid",
        "Trophies": 1
    },

    "Sunrisers Hyderabad (SRH)": {
        "Captain": "Pat Cummins",
        "Coach": "Daniel Vettori",
        "Trophies": 1
    },

    "Delhi Capitals (DC)": {
        "Captain": "Axar Patel",
        "Coach": "Hemang Badani",
        "Trophies": 0
    },

    "Punjab Kings (PBKS)": {
        "Captain": "Shreyas Iyer",
        "Coach": "Ricky Ponting",
        "Trophies": 0
    },

    "Lucknow Super Giants (LSG)": {
        "Captain": "Rishabh Pant",
        "Coach": "Justin Langer",
        "Trophies": 0
    },

    "Gujarat Titans (GT)": {
        "Captain": "Shubman Gill",
        "Coach": "Ashish Nehra",
        "Trophies": 1
    }
}

# Sidebar
st.sidebar.title("🏏 IPL Menu")

selected_team = st.sidebar.selectbox(
    "Select Team",
    list(teams.keys())
)

# Team Details
st.header(selected_team)

st.write("### Team Information")
st.write("*Captain:*", teams[selected_team]["Captain"])
st.write("*Coach:*", teams[selected_team]["Coach"])
st.write("*IPL Trophies:*", teams[selected_team]["Trophies"])

st.markdown("---")

st.subheader("📋 All IPL Teams")

for team in teams:
    st.write("❤️", team)

st.markdown("---")

st.success("Created Using Python + Streamlit 👌")















    

