import streamlit as st
from datetime import datetime
import time

# Page configuration
st.set_page_config(
    page_title="Chatbot Interface",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        background-color: #f5f5f5;
    }
    .stChatMessage {
        background-color: white;
        border-radius: 10px;
        padding: 10px;
        margin: 5px 0;
    }
    .chat-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_started" not in st.session_state:
    st.session_state.chat_started = False

# Sidebar configuration
with st.sidebar:
    st.title("⚙️ Settings")
    
    # Bot personality selection
    bot_personality = st.selectbox(
        "Bot Personality",
        ["Friendly", "Professional", "Humorous", "Technical"],
        index=0
    )
    
    # Response delay simulation
    response_delay = st.slider(
        "Response Delay (seconds)",
        min_value=0.0,
        max_value=2.0,
        value=0.5,
        step=0.1
    )
    
    st.divider()
    
    # Chat statistics
    st.subheader("📊 Chat Statistics")
    st.metric("Total Messages", len(st.session_state.messages))
    user_messages = len([m for m in st.session_state.messages if m["role"] == "user"])
    bot_messages = len([m for m in st.session_state.messages if m["role"] == "assistant"])
    st.metric("Your Messages", user_messages)
    st.metric("Bot Responses", bot_messages)
    
    st.divider()
    
    # Clear chat button
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.session_state.chat_started = False
        st.rerun()
    
    st.divider()
    
    # About section
    with st.expander("ℹ️ About"):
        st.write("""
        **Chatbot Interface v1.0**
        
        This is a modern chatbot interface built with Streamlit.
        
        Features:
        - Real-time chat interface
        - Multiple bot personalities
        - Chat history management
        - Message timestamps
        - Responsive design
        """)

# Main chat interface
st.markdown('<div class="chat-header">💬 Chatbot Interface</div>', unsafe_allow_html=True)

# Welcome message
if not st.session_state.chat_started:
    st.info("👋 Welcome! Start chatting by typing a message below.")
    st.session_state.chat_started = True

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "timestamp" in message:
            st.caption(f"🕒 {message['timestamp']}")

# Function to generate bot response based on personality
def generate_response(user_input, personality):
    """Generate a response based on the selected personality"""
    
    responses = {
        "Friendly": [
            f"That's interesting! You mentioned: '{user_input}'. Tell me more!",
            f"I love chatting with you! About '{user_input}' - that's a great topic!",
            f"Thanks for sharing! '{user_input}' sounds fascinating. What else would you like to discuss?",
        ],
        "Professional": [
            f"Thank you for your input regarding '{user_input}'. I've processed your message.",
            f"I acknowledge your message: '{user_input}'. How may I assist you further?",
            f"Understood. Regarding '{user_input}', I'm here to help with any questions.",
        ],
        "Humorous": [
            f"Ha! '{user_input}' - that's a good one! You know what they say... just kidding, I'm a bot! 😄",
            f"'{user_input}', you say? My circuits are tingling with excitement! ⚡",
            f"Beep boop! Processing '{user_input}'... Just kidding, I got it! What's next? 🤖",
        ],
        "Technical": [
            f"Input received: '{user_input}'. Processing query with natural language understanding algorithms.",
            f"Query: '{user_input}' | Status: Acknowledged | Response: Ready for further technical discussion.",
            f"[LOG] User input: '{user_input}' | [STATUS] Parsed successfully | [ACTION] Awaiting next command.",
        ]
    }
    
    import random
    return random.choice(responses.get(personality, responses["Friendly"]))

# Chat input
if prompt := st.chat_input("Type your message here..."):
    # Get current timestamp
    timestamp = datetime.now().strftime("%H:%M:%S")
    
    # Add user message to chat history
    st.session_state.messages.append({
        "role": "user",
        "content": prompt,
        "timestamp": timestamp
    })
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
        st.caption(f"🕒 {timestamp}")
    
    # Simulate bot thinking
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            time.sleep(response_delay)
            
            # Generate bot response
            response = generate_response(prompt, bot_personality)
            bot_timestamp = datetime.now().strftime("%H:%M:%S")
            
            st.markdown(response)
            st.caption(f"🕒 {bot_timestamp}")
    
    # Add bot response to chat history
    st.session_state.messages.append({
        "role": "assistant",
        "content": response,
        "timestamp": bot_timestamp
    })
    
    # Rerun to update the chat
    st.rerun()

# Footer
st.divider()
st.markdown(
    """
    <div style='text-align: center; color: #666; padding: 20px;'>
        <p>Built with ❤️ using Streamlit | © 2025 Chatbot Interface</p>
    </div>
    """,
    unsafe_allow_html=True
)
