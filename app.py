
import os
import streamlit as st
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

st.set_page_config(
    page_title="Student Management"
)

# MongoDB connection
@st.cache_resource
def connect_db():
    client = MongoClient(
        os.getenv("MONGO_URI"),
        serverSelectionTimeoutMS=5000
    )

    client.admin.command("ping")

    db = client[os.getenv("MONGO_DATABASE")]

    return db["students"]


collection = connect_db()

# Application title
st.title("Student Management System")

st.divider()

# Student form
st.subheader("Add Student")

with st.form("student_form"):

    name = st.text_input("Student Name")

    age = st.number_input(
        "Age",
        min_value=1,
        max_value=100,
        step=1
    )

    department = st.selectbox(
        "Department",
        [
            "Computer Engineering",
            "Information Technology",
            "Mechanical Engineering",
            "Civil Engineering",
            "Electronics Engineering"
        ]
    )

    city = st.text_input("City")

    email = st.text_input("Email")

    submit = st.form_submit_button("Add Student")

    if submit:

        if not name.strip() or not city.strip() or not email.strip():
            st.error("Please fill all fields.")

        elif "@" not in email:
            st.error("Enter a valid email address.")

        else:
            student = {
                "name": name.strip(),
                "age": age,
                "department": department,
                "city": city.strip(),
                "email": email.strip()
            }

            collection.insert_one(student)

            st.success("Student added successfully!")

st.divider()

# Display students
st.subheader("Student Records")

students = list(collection.find({}, {"_id": 0}))

if students:
    st.dataframe(students, use_container_width=True)
    st.write("Total Students:", len(students))

else:
    st.info("No student records available.")
