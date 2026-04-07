# import streamlit as st
# import requests

# st.markdown("""
#     <style>
#     .stApp {
#         background-color: #0e1117;
#         color: white;
#     }
#     .stChatMessage {
#         border-radius: 10px;
#         padding: 10px;
#     }
#     .stTextInput > div > div > input {
#         background-color: #262730;
#         color: white;
#     }
#     </style>
# """, unsafe_allow_html=True)

# # create the title for the page
# st.title("🤝 Your Personal Assistant")



# # add subheader
# st.subheader("What can your personal assistant do?")

# # create a list of what your assistant can do
# st.markdown("""
#             1. Answer questions on various topics.   
#             2. Arrange Calendar events and meetings.  
#             3. Read your emails and send replies, can even summarize them for you.
#             4. Manage your tasks and to-do lists.
#             5. Take quick notes for you.
#             6. Track your expenses and budgeting.
#             """)

# # add chats subheader
# st.subheader("💬 Chat with your assistant")

# # create a session state for message history
# if "messages" not in st.session_state:
#     st.session_state.messages = []

# # show the messages in chat history
# for message in st.session_state.messages:
#     with st.chat_message(message["role"]):
#         st.markdown(message["content"])

# # create a chat input box
# user_message = st.chat_input()

      
# # if user sends a message
# if user_message:
#     with st.chat_message("user"):
#         st.markdown(user_message)
#         # append the user message to message history
#         st.session_state.messages.append({"role": "user", "content": user_message})
    
#     # send the user message to the n8n webhook
#     response = requests.post(
#         "http://localhost:5678/webhook-test/483d5a44-4eb5-477f-9276-017b829642dd",  # replace with your n8n webhook URL
#         json={"message": user_message}
#     )
    
#     # get the AI response from webhook
#     ai_response = response.json()[0]["output"]
    
#     # display the AI response in chat
#     with st.chat_message("assistant"):
#         st.markdown(ai_response)
#         # append the AI response to message history
#         st.session_state.messages.append({"role": "assistant", "content": ai_response})



import streamlit as st
import requests

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="TaskFlow AI",
    page_icon="🤖",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
body {
    background-color: #0e1117;
}
.stApp {
    background-color: #0e1117;
    color: white;
}
.chat-container {
    max-width: 800px;
    margin: auto;
}
.stChatMessage {
    border-radius: 12px;
    padding: 10px;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚙️ TaskFlow AI")
st.sidebar.markdown("### Features")
st.sidebar.write("🤖 AI Chat")
st.sidebar.write("📅 Calendar")
st.sidebar.write("📧 Email Automation")
st.sidebar.write("📝 Notes")
st.sidebar.write("💰 Expense Tracker")

st.sidebar.markdown("---")
st.sidebar.info("Status: Online ✅")

# ---------------- HEADER ----------------
st.markdown(
    "<h1 style='text-align: center;'>🤝 TaskFlow AI Assistant</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align: center; color: gray;'>Your smart productivity and automation assistant</p>",
    unsafe_allow_html=True
)

st.write("---")

# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- CHAT DISPLAY ----------------
for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar="🤖" if message["role"] == "assistant" else "👤"):
        st.markdown(message["content"])

# ---------------- INPUT ----------------
user_message = st.chat_input("Type your message...")

# ---------------- CHAT LOGIC ----------------
if user_message:
    # Display user message
    with st.chat_message("user", avatar="👤"):
        st.markdown(user_message)

    st.session_state.messages.append({
        "role": "user",
        "content": user_message
    })

    # Call n8n webhook
    with st.spinner("Thinking..."):
        try:
            response = requests.post(
                "http://localhost:5678/webhook-test/483d5a44-4eb5-477f-9276-017b829642dd",
                json={"message": user_message}
            )

            if response.status_code == 200:
                ai_response = response.json()[0]["output"]
            else:
                ai_response = "⚠️ Error: Unable to get response from server."

        except Exception as e:
            ai_response = f"⚠️ Error: {str(e)}"

    # Display AI response
    with st.chat_message("assistant", avatar="🤖"):
        st.markdown(ai_response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": ai_response
    })