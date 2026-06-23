import streamlit as st
import requests
import json

# Set up the browser tab title and layout configuration
st.set_page_config(
    page_title="QwenPulse AI",
    page_icon="🤖",
    layout="centered"
)

# Sidebar with system info for portfolio visibility
with st.sidebar:
    st.title("🤖 QwenPulse AI")
    st.markdown("---")
    st.markdown("**Engine:** Ollama Serving Layer")
    st.markdown("**Model:** Qwen 3.5 (9B Params)")
    st.markdown("**Hardware:** Apple M4 Architecture")
    st.markdown("---")
    
    # Add a reset button to clear the session state clean
    if st.button("Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Main app heading
st.title("QwenPulse AI")
st.caption("A production-optimized local assistant running entirely on Apple Silicon.")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display conversation history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Message QwenPulse..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # API request to the local Qwen 3.5 9B endpoint
    response = requests.post(
        "http://localhost:11434/v1/chat/completions",
        json={
            "model": "qwen3.5:9b", 
            "messages": st.session_state.messages,
            "stream": True
        },
        stream=True
    )
    
    # Token chunk stream generator
    def stream_chunks():
        for line in response.iter_lines():
            if line:
                line_str = line.decode('utf-8').replace('data: ', '')
                if line_str != '[DONE]':
                    try:
                        chunk = json.loads(line_str)
                        content = chunk['choices'][0]['delta'].get('content', '')
                        yield content
                    except Exception:
                        pass

    # Stream the assistant's response live
    with st.chat_message("assistant"):
        answer = st.write_stream(stream_chunks())
        
    st.session_state.messages.append({"role": "assistant", "content": answer})