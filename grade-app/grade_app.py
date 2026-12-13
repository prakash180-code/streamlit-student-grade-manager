import streamlit as st

# Page title
st.title("Student Grade Manager")

# Initialize student list
if "students" not in st.session_state:
    st.session_state.students = []


# Calculate student grade (same as Day 2)
def get_grade(mark):

    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# Form to add a student
with st.form("add"):

    name = st.text_input("Name")

    mark = st.number_input(
        "Mark",
        min_value=0.0,
        max_value=100.0,
        step=1.0
    )

    submitted = st.form_submit_button("Add")

    if submitted:

        if name.strip():

            st.session_state.students.append({
                "Name": name.strip(),
                "Mark": mark,
                "Grade": get_grade(mark)
            })

            st.success(f"{name} added successfully!")

        else:
            st.error("Please enter a student name.")


# Display student results and class metrics
if st.session_state.students:

    st.subheader("Student Results")

    st.table(st.session_state.students)

    marks = [
        student["Mark"]
        for student in st.session_state.students
    ]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    col1, col2, col3 = st.columns(3)

    col1.metric("Class Average", f"{average:.1f}")
    col2.metric("Highest", f"{highest:g}")
    col3.metric("Lowest", f"{lowest:g}")