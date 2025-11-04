from langgraph.graph import StateGraph,START,END
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from typing import TypedDict,Annotated
from pydantic import BaseModel
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph.message import add_messages
from langchain_core.messages import SystemMessage,HumanMessage,BaseMessage,AIMessage
import sqlite3


load_dotenv()


model= ChatGoogleGenerativeAI(model='gemini-2.0-flash')
# class model():
#     def invoke(self,chat):
#         return [{'role':'ai','content':AIMessage(content=('how '))}]
# model=model()

class chat(TypedDict):
    # input:str
    # output:str
    chat:Annotated[list[BaseMessage],add_messages]




def start(state:chat):
    chat=state['chat']
    result=model.invoke(chat)
    return {'chat':[result]}

con=sqlite3.connect(database='data.db',check_same_thread=False)
checkpointer=SqliteSaver (conn=con)

g=StateGraph(chat)

g.add_node('chat_node',start)
g.add_edge(START,'chat_node') 
g.add_edge('chat_node',END)


chat_bot=g.compile(checkpointer=checkpointer)

# initial={'chat':[HumanMessage(content='help me')]}
# config={'configurable':{'thread_id':'strooi'}}
# final=chat_bot.invoke(initial,config=config)
# print(final)
# print('*'*30)
# previow=chat_bot.get_state(config=config)
# print(previow.values['chat'])

def get_all_threads():
    all_thread=set()
    for cp in checkpointer.list(None): 
        all_thread.add(cp.config['configurable']['thread_id']) 
    return list(all_thread)