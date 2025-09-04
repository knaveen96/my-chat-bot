import streamlit as st              
from chatbot import NaveenChatBot    

st.set_page_config(page_title="Naveen Chatbot", page_icon="🤖")
st.title("🤖 Naveen AI Chatbot")

bot = NaveenChatBot()

if "history" not in st.session_state:
    st.session_state.history = []

user_input = st.chat_input("Type your message...")

if user_input:
    response = bot.ask(user_input, st.session_state.history)

    st.session_state.history.append(("You", user_input))
    st.session_state.history.append(("Bot", response))

for role, message in st.session_state.history:
    if role == "You":
        st.markdown(f"**🧑 {role}:** {message}")
    else:
        st.markdown(f"**🤖 {role}:** {message}")
