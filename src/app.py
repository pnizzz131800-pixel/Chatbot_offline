import streamlit as st 
import utils 

# ====================== Configuration ======================

model = 'qwen2.5-coder:7b' 

# ====================== Main Page Title ======================

st.title("🦙 Offline Chatbot Project") 

# ====================== Initialize Chat History ======================

if 'message' not in st.session_state: 
    st.session_state['message'] = [{'role':'assistant', 
                                    'content':'How Can I Help You'}] 

# ====================== Display Chat History ======================

for msg in st.session_state['message']: 
    st.chat_message(msg['role']).write(msg['content']) 

# ====================== User Input and Response ======================

prompt = st.chat_input("Enter Your Qustion:") 
if prompt: 
    st.chat_message('user').write(prompt) 
    st.session_state['message'].append({'role':'user', 'content':prompt}) 
    with st.spinner("Wait for the AI ​​to respond..."): 
        result = utils.call_ollama(model, prompt) 
 
        st.chat_message('assistant').write(result) 
        st.session_state['message'].append({'role':'assistant', 'content':result})