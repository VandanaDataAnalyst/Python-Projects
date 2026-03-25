import streamlit as st
import random

st.title("🎯 Hangman Game")

# Word list
words = ["python", "streamlit", "developer", "programming", "data", "science"]

# Initialize session state
if "word" not in st.session_state:
    st.session_state.word = random.choice(words)
    st.session_state.guessed = []
    st.session_state.attempts = 6
    st.session_state.game_over = False

word = st.session_state.word
guessed = st.session_state.guessed

# Display word with blanks
display_word = ""
for letter in word:
    if letter in guessed:
        display_word += letter + " "
    else:
        display_word += "_ "

st.write("Word:", display_word)

# Input letter
guess = st.text_input("Enter a letter:").lower()

if st.button("Guess"):
    if guess and guess not in guessed:
        guessed.append(guess)

        if guess not in word:
            st.session_state.attempts -= 1
            st.error("❌ Wrong guess!")

    elif guess in guessed:
        st.warning("⚠️ Already guessed!")

# Show attempts
st.write(f"Remaining Attempts: {st.session_state.attempts}")

# Check win
if all(letter in guessed for letter in word):
    st.success("🎉 You Won!")
    st.session_state.game_over = True

# Check lose
if st.session_state.attempts == 0:
    st.error(f"💀 You Lost! Word was: {word}")
    st.session_state.game_over = True

# Restart
if st.button("Restart Game 🔄"):
    st.session_state.word = random.choice(words)
    st.session_state.guessed = []
    st.session_state.attempts = 6
    st.session_state.game_over = False