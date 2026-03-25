import streamlit as st
import random

st.title("🐍 Snake and Ladder Game")

# Initialize session state
if "player_pos" not in st.session_state:
    st.session_state.player_pos = 0

# Define snakes and ladders
snakes = {
    99: 10,
    95: 56,
    70: 55,
    52: 42,
    25: 2
}

ladders = {
    6: 25,
    11: 40,
    60: 85,
    46: 90,
    17: 69
}

# Dice roll
if st.button("Roll Dice 🎲"):
    dice = random.randint(1, 6)
    st.write(f"You rolled: {dice}")

    st.session_state.player_pos += dice

    # Check win condition
    if st.session_state.player_pos > 100:
        st.session_state.player_pos -= dice

    # Check ladders
    if st.session_state.player_pos in ladders:
        st.success("🎉 Ladder! Climb up!")
        st.session_state.player_pos = ladders[st.session_state.player_pos]

    # Check snakes
    elif st.session_state.player_pos in snakes:
        st.error("🐍 Snake! Go down!")
        st.session_state.player_pos = snakes[st.session_state.player_pos]

# Show position
st.write(f"📍 Your Position: {st.session_state.player_pos}")

# Win message
if st.session_state.player_pos == 100:
    st.balloons()
    st.success("🏆 You Win!")

# Reset button
if st.button("Restart Game 🔄"):
    st.session_state.player_pos = 0