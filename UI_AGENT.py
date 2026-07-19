from dotenv import load_dotenv
import os
import requests
import streamlit as st
from streamlit_lottie import st_lottie

from langchain_mistralai import ChatMistralAI
from langchain.tools import tool
from langchain.agents import create_agent
from tavily import TavilyClient

load_dotenv()

# -----------------------
# Page Config
# -----------------------

st.set_page_config(
    page_title="AI Weather Assistant",
    page_icon="🌤",
    layout="wide"
)

# -----------------------
# CSS
# -----------------------

st.markdown("""
<style>

.stApp{
background:linear-gradient(-45deg,#1CB5E0,#000851,#6dd5fa,#2980b9);
background-size:400% 400%;
animation:gradient 15s ease infinite;
}

@keyframes gradient{
0%{background-position:0% 50%;}
50%{background-position:100% 50%;}
100%{background-position:0% 50%;}
}

.title{
text-align:center;
font-size:45px;
font-weight:bold;
color:white;
margin-top:20px;
}

.subtitle{
text-align:center;
font-size:20px;
color:white;
margin-bottom:20px;
}

.card{
background:rgba(255,255,255,.15);
backdrop-filter:blur(15px);
padding:20px;
border-radius:20px;
color:white;
box-shadow:0 8px 32px rgba(0,0,0,.2);
margin-top:15px;
}

.chat{
background:white;
padding:15px;
border-radius:15px;
margin:10px;
}

</style>
""",unsafe_allow_html=True)

# -----------------------
# Lottie
# -----------------------

def load_lottie(url):
    r=requests.get(url)
    return r.json()

lottie=load_lottie(
"https://assets4.lottiefiles.com/packages/lf20_jmBauI.json"
)

st_lottie(lottie,height=220)

st.markdown("<div class='title'>🌦 AI Weather & News Assistant</div>",unsafe_allow_html=True)

st.markdown("<div class='subtitle'>Powered by Mistral AI + OpenWeather + Tavily</div>",unsafe_allow_html=True)

# -----------------------
# Tools
# -----------------------

@tool
def get_weather(city:str)->str:
    """Get weather"""

    api=os.getenv("OPENWEATHER_API_KEY")

    url=f"http://api.openweathermap.org/data/2.5/weather?q={city},IN&appid={api}&units=metric"

    r=requests.get(url)

    data=r.json()

    if str(data.get("cod"))!="200":
        return "City not found"

    temp=data["main"]["temp"]

    desc=data["weather"][0]["description"]

    humidity=data["main"]["humidity"]

    return f"""
🌤 Weather : {desc}

🌡 Temperature : {temp}°C

💧 Humidity : {humidity}%
"""

tavily=TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def get_news(city:str)->str:
    """Latest News"""

    result=tavily.search(
        query=f"latest news in {city}",
        max_results=3
    )

    text=""

    for item in result["results"]:
        text+=f"""
### {item['title']}

{item['content']}

🔗 {item['url']}

---
"""

    return text

# -----------------------
# Agent
# -----------------------

llm=ChatMistralAI(model="mistral-small-2506")

agent=create_agent(
    llm,
    tools=[get_weather,get_news],
    system_prompt="You are a helpful city assistant."
)

# -----------------------
# Chat History
# -----------------------

if "messages" not in st.session_state:
    st.session_state.messages=[]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -----------------------
# Input
# -----------------------

prompt=st.chat_input("Ask anything...")

if prompt:

    st.session_state.messages.append(
        {"role":"user","content":prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.spinner("🤖 Thinking..."):

        result=agent.invoke({
            "messages":[
                {
                    "role":"user",
                    "content":prompt
                }
            ]
        })

        answer=result["messages"][-1].content

    with st.chat_message("assistant"):
        st.markdown(answer)

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":answer
        }
    )