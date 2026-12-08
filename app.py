import streamlit as st

st.title("Қарапайым есептеу қосымшасы")
st.write("Екі санның қосындысын есептеу")

first_number = st.number_input("Бірінші санды енгізіңіз", value=0)
second_number = st.number_input("Екінші санды енгізіңіз", value=0)

if st.button("Қосу"):
    total = first_number + second_number
    st.text(f"Қосынды: {total}")
