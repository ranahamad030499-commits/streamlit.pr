import streamlit as st

st.write("layout Demo")

col1, col2, = st.columns(2)

with col1:
    st.header("6. using forms (grouped widgets)")
    
    with st.form("my_form"):
        f_name = st.text_input("First name")
        f_age = st.number_input("Age", 0, 120, 18)
        f_submit = st.form_submit_button("Submit form")

    if f_submit:
        st.success(f"form submitted: Name : {f_name}, Age : {f_age}")
with col2:
   st.header("5. Misc Widgets (Special purpose)")

date = st.date_input("pick a date")
time = st.time_input("pick a time")
color=st.color_picker("pick a color", "#a8f000")
upload_file = st.file_uploader("upload a file")

st.write(f"Date = {date}")
st.write(f"Time = {time}")
st.write(f"Color = {color}")
if upload_file:
    st.success(f"file '{upload_file.name}' uploaded successfully")