import os
import random
import streamlit as st
from groq import Groq
from dotenv import load_dotenv
from datetime import datetime
from prompts import SYSTEM_PROMPT
from affirmations import affirmations

# ---------------- LOAD ENV ----------------

load_dotenv()

api_key = st.secrets.get("GROQ_API_KEY", os.getenv("GROQ_API_KEY"))

client = Groq(api_key=api_key)
# ---------------- PAGE CONFIG ----------------


st.set_page_config(
    page_title="🩷 PetitePower AI",
    page_icon="🩷",
    layout="wide",
    initial_sidebar_state="expanded"
)

def load_css():

    with open("style.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()
# ---------------- SIDEBAR ----------------

st.sidebar.title("💜 PetitePower AI")
st.sidebar.markdown("### Your Daily Companion")

page = st.sidebar.radio(
    "Choose a Feature",
    [
        "🏠 Home",
        "🌸 Daily Affirmation",
        "🎯 Daily Challenge",
        "📖 Journal",
        "ℹ️ About"
    ]
)

# ===================================================
# HOME PAGE
# ===================================================

if page == "🏠 Home":

    st.title("💜 PetitePower AI")
    st.subheader("Confidence isn't measured in inches.")

    st.write(
        "Share what's on your mind, and I'll encourage you with kindness and positivity. 🌸"
    )

    user_input = st.text_area(
        "How are you feeling today?"
    )

    if st.button("✨ Get Motivation"):

        if user_input.strip():

            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "system",
                        "content": SYSTEM_PROMPT
                    },
                    {
                        "role": "user",
                        "content": user_input
                    }
                ]
            )

            st.success(response.choices[0].message.content)

        else:
            st.warning("Please enter something first.")

# ===================================================
# DAILY AFFIRMATION
# ===================================================

elif page == "🌸 Daily Affirmation":

    st.title("🌸 Today's Confidence Boost")

    st.write(
        "Start your day with a positive reminder."
    )

    if "affirmation" not in st.session_state:
        st.session_state.affirmation = random.choice(affirmations)

    st.success(st.session_state.affirmation)

    if st.button("✨ Generate New Affirmation"):
        st.session_state.affirmation = random.choice(affirmations)
        st.rerun()

# ===================================================
# DAILY CHALLENGE
# ===================================================

elif page == "🎯 Daily Challenge":

    challenges = [

        "💜 Smile at yourself in the mirror and compliment yourself.",

        "🌸 Wear an outfit that makes you feel confident.",

        "✨ Write down three things you love about yourself.",

        "🌼 Walk confidently for five minutes today.",

        "💖 Compliment another woman today.",

        "🌈 Avoid comparing yourself to anyone for the whole day.",

        "🎉 Celebrate one achievement, no matter how small."

    ]

    st.title("🎯 Today's Confidence Challenge")

    if "challenge" not in st.session_state:
        st.session_state.challenge = random.choice(challenges)

    st.info(st.session_state.challenge)

    if st.button("🎲 New Challenge"):
        st.session_state.challenge = random.choice(challenges)
        st.rerun()

# ===================================================
# JOURNAL
# ===================================================

# ===================================================
# JOURNAL
# ===================================================

elif page == "📖 Journal":

    st.title("📖 Confidence Journal")
    st.write("Write your thoughts, feelings, or achievements. 🌸")

    journal = st.text_area(
        "Today's Journal Entry",
        height=200,
        placeholder="Write how you're feeling today..."
    )

    col1, col2 = st.columns(2)

    # ---------------- SAVE ----------------

    with col1:

        if st.button("💾 Save Entry", use_container_width=True):

            if journal.strip():

                with open("journal.txt", "a", encoding="utf-8") as file:

                    file.write(f"📅 {datetime.now().strftime('%d %B %Y | %I:%M %p')}\n")
                    file.write(journal + "\n")
                    file.write("=" * 70 + "\n")

                st.success("Journal saved successfully! 💜")
                st.rerun()

            else:
                st.warning("Please write something first.")

    # ---------------- DELETE ----------------

    with col2:

        if st.button("🗑 Delete All Entries", use_container_width=True):

            open("journal.txt", "w", encoding="utf-8").close()

            st.success("All journal entries deleted.")
            st.rerun()

    st.divider()

    st.subheader("📚 Previous Entries")

    try:

        with open("journal.txt", "r", encoding="utf-8") as file:

            content = file.read().strip()

            if content:

                entries = content.split("=" * 70)

                entries = [entry.strip() for entry in entries if entry.strip()]

                for entry in reversed(entries):

                    st.markdown(
                        f"""
                        <div style="
                            background:white;
                            color:#111827;
                            padding:20px;
                            margin-bottom:20px;
                            border-radius:18px;
                            box-shadow:0 4px 12px rgba(0,0,0,0.08);
                            border-left:6px solid #EC4899;
                            white-space: pre-wrap;
                            font-size:16px;
                            line-height:1.7;
                        ">
                        {entry}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

            else:

                st.info("No journal entries yet.")

    except FileNotFoundError:

        st.info("No journal entries yet.")
# ===================================================
# ABOUT
# ===================================================

elif page == "ℹ️ About":

    st.title("💜 About PetitePower AI")

    st.write("""
### 🌸 Our Mission

PetitePower AI is designed to help petite women build confidence,
embrace self-love, and celebrate their uniqueness.

### ✨ Features

- 💬 AI Confidence Coach
- 🌸 Daily Affirmations
- 🎯 Daily Confidence Challenges
- 📖 Confidence Journal

Made with ❤️ using **Python, Streamlit, and Groq AI**.
""")
