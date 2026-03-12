from langchain.agents import create_agent
import os
from dotenv import load_dotenv
load_dotenv('.env_rev')
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver

os.environ['LANGCHAIN_API_KEY']=os.getenv('LANGCHAIN_API_KEY')
os.environ['GROQ_API_KEY']=os.getenv('GROQ_API_KEY')
os.environ['LANGCHAIN_PROJECT']='LANG_DEPLOY'
os.environ['LANGCHAIN_TRACING_V2']='true'

llm=ChatGroq(model='openai/gpt-oss-120b')

check_point=InMemorySaver()

config={"configurable":{"user_id":"user_1","thread_id":"thread_1"}}

sys_prompt="""  You are an expert data engineering AI assistant"""

agent=create_agent(model=llm,system_prompt=sys_prompt)

