import streamlit as st
from functions import get_todos, store_todos

todos = get_todos()

def add_todo():
    todo_local = st.session_state['new_todo'] + '\n'
    todos.append(todo_local)
    store_todos(todos)


st.title("My To-Do App")
st.subheader("This is my To-Do App")
st.write("This app is to improve your productivity")

for todo in todos:
    st.checkbox(todo)

st.text_input(label='', placeholder="Enter a new to-do",
              on_change=add_todo, key='new_todo')