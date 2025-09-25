import streamlit as st
import random

# Some sample Muslim baby names (you can expand this list later)
baby_names = {
    "Boys": ["Ahmad", "Ali", "Hassan", "Hussain", "Omar", "Yusuf", "Ibrahim", "Ismail", "Zayd", "Bilal"],
    "Girls": ["Aisha", "Fatima", "Khadija", "Maryam", "Sumayya", "Zainab", "Hafsa", "Sana", "Layla", "Amira"]
}

st.set_page_config(page_title="Muslim Baby Names Generator", page_icon="👶")

st.title("👶 Muslim Baby Names Generator")

st.write("Generate a random Muslim baby name for boys or girls.")

# Choose gender
gender = st.radio("Select Gender:", ("Boys", "Girls"))

# Generate button
if st.button("Generate Name"):
    name = random.choice(baby_names[gender])
    st.success(f"✨ Your random {gender[:-1]} name: **{name}**")

# Extra: allow both genders
if st.button("Surprise Me (Any Gender)"):
    category = random.choice(list(baby_names.keys()))
    name = random.choice(baby_names[category])
    st.success(f"✨ Surprise! A {category[:-1]} name: **{name}**")
