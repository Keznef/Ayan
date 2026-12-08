import streamlit as st

st.title("Баға калькуляторы")
st.write("Үш пән бойынша орташа бағаны есептеу")

grade1 = st.number_input("1-пән бағасы", value=0)
grade2 = st.number_input("2-пән бағасы", value=0)
grade3 = st.number_input("3-пән бағасы", value=0)

if st.button("Орташа бағаны есептеу"):
    average = (grade1 + grade2 + grade3) / 3
    st.success(f"Орташа баға: {average:.2f}")
