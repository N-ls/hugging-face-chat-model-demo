import streamlit as st
import requests

st.title("Hugging Face Chat Model")

if "llm_model" not in st.session_state:
    st.session_state["llm_model"] = "Qwen/Qwen2-0.5B-Instruct-GGUF"

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("What is up?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        messages=[
                {"role": m["role"], "content": m["content"]}
                for m in st.session_state.messages
            ]
        data = {
                "messages": messages
        }
        headers = {
            "Content-Type": "application/json"
        }
        response = requests.post('http://backend:8000/chat', json=data, headers=headers)
        data = response.json()
        content = data["answer"] 
        st.session_state.messages.append({"role": "assistant", "content": content})
        st.markdown(content)
    
