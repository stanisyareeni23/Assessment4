import streamlit as st
import requests
from datetime import date

API_URL = "http://127.0.0.1:8000"
st.title("User Authentication")


st.subheader("Signup")
s_email = st.text_input("Signup Email", key="signup_email")
s_password = st.text_input("Signup Password", type="password", key="signup_pass")

if st.button("Signup", key="signup_btn"):
    res = requests.post(f"{API_URL}/signup",json={"email": s_email, "password": s_password})
    if res.status_code == 200:
        st.success("Signup successful")

st.subheader("Login")
l_email = st.text_input("Login Email", key="login_email")
l_password = st.text_input("Login Password", type="password", key="login_pass")

if st.button("Login", key="login_btn"):
    res = requests.post(f"{API_URL}/login",json={"email": l_email, "password": l_password})
    data = res.json()
    if "token" in data:
        st.session_state.token = data["token"]
        st.success("Login successful")
    else:
        st.error("Invalid credentials")

if "token" in st.session_state:

    st.divider()
    st.title("Create Task")
    title = st.text_input("Title", key="create_title")
    description = st.text_area("Description", key="create_desc")
    due_date = st.date_input("Due Date", date.today(), key="create_due")
    priority = st.selectbox("Priority",["Low", "Medium", "High"],key="create_priority")
    if st.button("Create Task", key="create_btn"):
        res = requests.post(
            f"{API_URL}/tasks?user_id=1",
            json={"title": title,"description": description,"due_date": str(due_date),"priority": priority})
        if res.status_code == 200:
            st.success("Task created successfully")


    st.title("My Tasks")
    sort_option = st.selectbox("Sort By",["None", "due_date", "priority"],key="view_sort")
    if st.button("View Tasks", key="view_btn"):
        params = {"user_id": 1}
        if sort_option != "None":
            params["sort_by"] = sort_option
        response = requests.get(f"{API_URL}/tasks", params=params)
        if response.status_code == 200:
            tasks = response.json()
            if tasks:
                st.table(tasks)
            else:
                st.info("No tasks found")
        else:
            st.error(response.text)


    st.title("Update Task")
    task_id = st.number_input("Task ID", step=1, key="update_id")
    u_title = st.text_input("Title", key="update_title")
    u_desc = st.text_area("Description", key="update_desc")
    u_due = st.date_input("Due Date", date.today(), key="update_due")
    u_priority = st.selectbox("Priority"["Low", "Medium", "High"],key="update_priority")
    status = st.selectbox("Status",["Pending", "Completed"],key="update_status")

    if st.button("Update Task", key="update_btn"):
        response = requests.put(
            f"{API_URL}/tasks/{task_id}",
            json={"title": u_title,"description": u_desc,"due_date": str(u_due),"priority": u_priority,"status": status})
        if response.status_code == 200:
            st.success("Task updated successfully")


    st.title("Delete Task")
    del_id = st.number_input("Task ID", step=1, key="delete_id")
    if st.button("Delete Task", key="delete_btn"):
        response = requests.delete(f"{API_URL}/tasks/{del_id}")
        if response.status_code == 200:
            st.success("Task deleted successfully")


    st.title("Attach File to Task")

    uploaded_file = st.file_uploader("Upload PDF or Image",type=["pdf", "png", "jpg", "jpeg"],key="file_upload")
    if st.button("Upload File", key="upload_btn"):
        if uploaded_file:
            response = requests.post(f"{API_URL}/tasks/upload",files={"file": uploaded_file})
            if response.status_code == 200:
                st.success("File uploaded successfully")
