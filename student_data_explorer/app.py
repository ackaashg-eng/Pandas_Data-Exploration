import pandas as pd
import streamlit as st

st.set_page_config(page_title="Student Data Explorer", page_icon="🎓", layout="wide")
st.title("🎓 Student Data Explorer")
st.caption("Explore student scores using Pandas.")

student_ids = [101, 102, 103, 104, 105]
names = pd.Series(["Alice", "Bob", "Charlie", "David", "Emma"], index=student_ids)
ages = pd.Series([20, 21, 19, 22, 20], index=student_ids)
python_marks = pd.Series([85, 65, 92, 45, 78], index=student_ids)
ai_marks = pd.Series([90, 72, 88, 55, 82], index=student_ids)

students = pd.DataFrame({
    "Name": names,
    "Age": ages,
    "Python Marks": python_marks,
    "AI Marks": ai_marks,
})
students["Total Marks"] = students["Python Marks"] + students["AI Marks"]
students["Average Marks"] = students["Total Marks"] / 2

st.subheader("All Students")
st.dataframe(students, use_container_width=True)

highest = students.loc[students["Total Marks"].idxmax()]
lowest = students.loc[students["Total Marks"].idxmin()]
col1, col2, col3 = st.columns(3)
col1.metric("Class Average", f'{students["Average Marks"].mean():.2f}')
col2.metric("Passing Students", int((students["Average Marks"] >= 50).sum()))
col3.metric("Students Above 75", int((students["Average Marks"] > 75).sum()))

left, right = st.columns(2)
with left:
    st.markdown("#### Highest Scoring Student")
    st.write(highest)
with right:
    st.markdown("#### Lowest Scoring Student")
    st.write(lowest)

st.subheader("Students Scoring Above 75")
st.dataframe(students[students["Average Marks"] > 75], use_container_width=True)

st.subheader("Average Marks by Student")
st.bar_chart(students["Average Marks"])

st.download_button(
    "Download student data as CSV",
    students.to_csv().encode("utf-8"),
    file_name="student_scores.csv",
    mime="text/csv",
)
