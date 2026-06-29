import streamlit as st
from chatbot import get_response

# Page settings
st.set_page_config(
    page_title="AI Career & Placement Assistant",
    page_icon="🎯",
    layout="wide"
)

# Title
st.title("🎯 AI Career & Placement Assistant")
st.write("Get career guidance, placement preparation tips, salary insights, and certification recommendations.")

# Sidebar
with st.sidebar:
    st.header("📚 Categories")

    st.write("✅ Career Guidance")
    st.write("✅ Interview Preparation")
    st.write("✅ Resume Tips")
    st.write("✅ Salary Insights")
    st.write("✅ Certifications")

    st.markdown("---")

    st.subheader("💡 Example Questions")

    st.write("• How to become Data Analyst?")
    st.write("• Salary of AI Engineer")
    st.write("• Resume tips for freshers")
    st.write("• Python interview questions")
    st.write("• Best certification for Data Science")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous chats
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
user_input = st.chat_input("Ask your career question...")

if user_input:

    # Store user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.write(user_input)

    # Get bot response
    response = get_response(user_input)

    # Store bot response
    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

    with st.chat_message("assistant"):
        st.write(response)

# Clear chat button
st.markdown("---")

if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()