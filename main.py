import streamlit as st
import random

st.header("🎮 Number Guess Game")

if "secret" not in st.session_state:
    import random
    st.session_state.secret = random.randint(1, 10)

guess = st.number_input("1 se 10 ke beech number guess karo", min_value=1, max_value=10, step=1)
if st.button("Check Karo"):
    if guess == st.session_state.secret:
        st.success("🎉 WOW! Tum jeet gaye! Sahi guess kiya!")
        st.balloons()
        import random
        st.session_state.secret = random.randint(1, 10)
    elif guess < st.session_state.secret:
        st.warning("Thoda bada number try karo 👆")
    else:
        st.warning("Thoda chhota number try karo 👇")