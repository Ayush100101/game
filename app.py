import streamlit as st
import random

# Page config
st.set_page_config(page_title="Random Number Generator by Ayush", layout="wide")

# Title
st.markdown("<h1 style='text-align:center;'>🎲 Random Number Generator :-)</h1>", unsafe_allow_html=True)

# Initialize session state
if "remaining_numbers" not in st.session_state:
    st.session_state.remaining_numbers = list(range(1, 101))

# Center layout
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    # Random Number Button
    if st.button("Generate Random Number", use_container_width=True):
        if st.session_state.remaining_numbers:
            number = random.choice(st.session_state.remaining_numbers)
            st.session_state.remaining_numbers.remove(number)
            st.session_state.random_number = number
        else:
            st.session_state.random_number = "DONE"

    # Display the big number
    if "random_number" in st.session_state:
        st.markdown(
            f"""
            <h1 style="font-size:200px; text-align:center; margin-top:50px;">
                {st.session_state.random_number}
            </h1>
            """,
            unsafe_allow_html=True,
        )

    # Remaining count
    st.write(f"🔢 **Numbers remaining:** {len(st.session_state.remaining_numbers)}")

    # Reset Button
    if st.button("Reset", use_container_width=True):
        st.session_state.remaining_numbers = list(range(1, 101))
        st.session_state.random_number = ""
        st.info("🔄 Reset successful!")

