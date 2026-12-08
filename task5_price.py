import streamlit as st

st.title("Тауар құнын есептеу")
st.write("Тауардың бағасы мен санын енгізіңіз")

price = st.number_input("Бір тауардың бағасы (теңге)", value=0)
count = st.number_input("Тауар саны", value=0)

if st.button("Есептеу"):
    total_price = price * count
    st.success(f"Жалпы құны: {total_price} теңге")
