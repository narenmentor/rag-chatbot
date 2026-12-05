import streamlit as st  # library that turns Python into a web app
from rag import ask  # our RAG function

st.title('☕ BrewBuddy Assistant')  # big title at the top of the page
st.caption('Ask me about leave policy, refunds, or our coffee.')  # small text under the title

if 'messages' not in st.session_state:  # first time the page loads
    st.session_state.messages = []  # create an empty chat history that survives reruns

for msg in st.session_state.messages:  # replay all earlier messages
    with st.chat_message(msg['role']):  # draw a bubble for user or assistant
        st.markdown(msg['content'])  # show the message text inside the bubble

question = st.chat_input('Type your question here...')  # chat box at the bottom of the page

if question:  # runs only when the user sends something
    st.session_state.messages.append({'role': 'user', 'content': question})  # save the question in history
    with st.chat_message('user'):  # draw the user bubble
        st.markdown(question)  # show the question
    with st.chat_message('assistant'):  # draw the assistant bubble
        with st.spinner('Thinking...'):  # show a spinner while the model works
            answer, sources = ask(question)  # run the RAG pipeline
        st.markdown(answer)  # show the answer
        st.caption('Sources: ' + ', '.join(set(sources)))  # show the source files in small text
    st.session_state.messages.append({'role': 'assistant', 'content': answer})  # save the answer in history