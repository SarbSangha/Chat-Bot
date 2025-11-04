import streamlit as st
from backend import chat_bot,get_all_threads
import time
import uuid
from langchain_core.messages import SystemMessage,HumanMessage,BaseMessage,AIMessage




# ######################## UTILITY FUNCTION#############################

def get_thread():
    thread_id=uuid.uuid4()
    return thread_id 

def reset_chat():
    thread_id=get_thread()
    st.session_state['thread_id']=thread_id
    add_thread(st.session_state['thread_id'])
    st.session_state['message_history']=[]

def add_thread(thread_id):
    if thread_id not in st.session_state['chat_thread']:
        st.session_state['chat_thread'].append(thread_id)


def load_conversation(thread_id):
    return chat_bot.get_state(config={'configurable':{'thread_id':thread_id}}).values['chat']


def display(msg):
    st.session_state['']

def match(user_input):
    return {st.session_state['thread_id']:user_input}
        






# ###########################SESSION SETUP##############################



if 'message_history' not in st.session_state:
    st.session_state['message_history']=[]


if 'thread_id' not in st.session_state:
    st.session_state.thread_id = get_thread()


if 'chat_thread' not in st.session_state:
    st.session_state['chat_thread']=get_all_threads()

add_thread(st.session_state['thread_id'])

if 'pair' not in st.session_state:
    st.session_state['pair']={}



CONFIG={'configurable':{'thread_id':st.session_state['thread_id']}}



# ##########################slide bar##################################

st.sidebar.title("CHAT BOT")
if st.sidebar.button('New Chat'):
    reset_chat()
st.sidebar.header('My Chats')

for thread_id in st.session_state['chat_thread']:
    if thread_id in st.session_state['pair']:
        # If it exists, use it as the button label
        button_label = st.session_state['pair'][thread_id]
        if st.sidebar.button(st.session_state['pair'][thread_id],key=thread_id):
            st.session_state['thread_id']=thread_id
            messages= load_conversation(thread_id)

            temp_msg=[]

            for msg in messages:
                if isinstance(msg,HumanMessage):
                    role='user'
                else:
                    role='assistant'
                temp_msg.append({'role':role,'content':msg.content})
            st.session_state['message_history']=temp_msg
    else:
        # If no first message exists, show a default placeholder
        # This prevents the app from crashing on new, empty chats
        st.sidebar.button(f"New Chat ({str(thread_id)[:8]})", key=thread_id)

# ########################### main ui ####################################

for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])

user_input=st.chat_input('TYPE HERE')

if user_input:
    st.session_state['message_history'].append({'role':'user','content':user_input})
    with st.chat_message('user'):
        st.text(user_input)
    if st.session_state['thread_id'] not in st.session_state['pair']:
        st.session_state['pair'][st.session_state['thread_id']] = user_input
        


if user_input:
    query={'chat':user_input}
    result=chat_bot.stream(query,stream_mode='messages',config=CONFIG)
    with st.chat_message('assistant'):
        responce = st.write_stream(msg.content for msg,meta in result)
    st.session_state['message_history'].append({'role':'assistant','content':responce})
