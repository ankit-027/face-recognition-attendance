import streamlit as st
import subprocess
import pandas as pd
import os
from datetime import date


st.markdown("""
<style>

div.stButton > button {
    background: #4CAF50;
    color: white;
    font-size: 18px;
    border-radius: 12px;
    padding: 10px 25px;
    transition: 0.3s;
}

div.stButton > button:hover {
    box-shadow: 0 0 15px #4CAF50;
    transform: scale(1.05);
}

</style>
""", unsafe_allow_html=True)


st.markdown("""
<style>
.title {
    font-family: 'Poppins', sans-serif;
    font-size: 44px;
    font-weight: 700;
    text-align: center;
    background: linear-gradient(90deg,#0036ff,#00bfff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 25px;
}
</style>

<h1 class="title">Face Recognition Attendance System</h1>
""", unsafe_allow_html=True)



# ---------- ADD FACE ----------

st.markdown(
    "<h1 style='color:#ffff00;font-size:35px;'>Add New Face</h1>",
    unsafe_allow_html=True
)
name=st.text_input("Enter Name")

if st.button("Capture Face"):
    
    if name=="":
        st.warning("Please enter name")
    
    else:
        result=subprocess.run(
            ["python","addface.py",name],
            capture_output=True,
            text=True
        )

        if "SUCCESS" in result.stdout:
            st.success("Face Added Successfully")

        else:
            st.error("Face capture failed")

# ---------- DELETE USER ----------

st.markdown(
    "<h1 style='color:#ffff00;font-size:35px;'>Delete User</h1>",
    unsafe_allow_html=True
)
delete_name=st.text_input("Enter name to delete")

if st.button("Delete Face"):

    result=subprocess.run(
        ["python","delete.py",delete_name],
        capture_output=True,
        text=True
    )

    if "DELETED" in result.stdout:
        st.success(f"{delete_name} detail deleted successfully")

    elif "NOTFOUND" in result.stdout:
        st.warning(f"{delete_name} detail not found")

    else:
        st.error("Delete failed")

# ---------- START ATTENDANCE ----------

st.markdown(
    "<h1 style='color:#ffff00;font-size:35px;'>Start Attendance</h1>",
    unsafe_allow_html=True
)
if st.button("Start Camera Attendance"):

    st.info("Camera starting... press '0' to mark attendance")
    subprocess.Popen(["python","markattendance.py"])

# ---------- VIEW ATTENDANCE ----------

st.markdown(
    "<h1 style='color:#ffff00;font-size:35px;'>View Attendance</h1>",
    unsafe_allow_html=True
)
selected_date=st.date_input("Select Date")

formatted_date=selected_date.strftime("%d-%m-%Y")

file_path="Attendance/Attendance_"+formatted_date+".csv"

if os.path.exists(file_path):

    df=pd.read_csv(file_path)
    df.index = df.index+1
    df.index.name = "S.No"
    st.dataframe(df)

else:
    st.warning("No attendance found for this date")