import streamlit as st
from time import sleep


@st.fragment
def load_birthday():
    age = st.slider("Select your age", 0, 100)
    present = st.selectbox("Select a present", ["Toy Car", "Doll", "Puzzle", "Board Game"])
    st.write(f"You are {age} years old and you selected a {present}.")


def main():
    st.title("This is the main content")
    sleep(3)
    st.markdown("This is the main content after 3 seconds.")
    load_birthday()
   




if __name__ == "__main__":
    main()
