import streamlit as st

def main():
    st.title("Welcome to the Project Management Dashboard")
    st.write("This application displays project targets for our organization.")
    st.write("You can view the project targets by clicking the link below:")
    st.markdown("[View Project Targets](pages/targets.py)")

if __name__ == "__main__":
    main()