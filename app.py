from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage

st.title("専門家によるチャットボットへようこそ")

st.write("このチャットボットは、専門家の知識を活用して質問に答えます。質問を入力してください。")
st.write("#### 1.健康の専門家")
st.write("健康に関する質問に答えます。例えば、'健康的なな食事とは何ですか？'など。")
st.write("#### 2.旅行の専門家")
st.write("旅行に関する質問に答えます。例えば、'おすすめの旅行先はどこですか？'など。")

selected_item = st.radio("専門家を選択してください", ("健康の専門家", "旅行の専門家"))

st.divider()

llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.5)

if selected_item == "健康の専門家": 
    input_message_health = st.text_input(label="健康に関する質問を入力してください。")

    health_messages = [
        SystemMessage(content="あなたは健康の専門家です。健康に関する質問に答えてください。"),
        HumanMessage(content=input_message_health)
    ]
    if st.button("送信", key="health"):
        with st.spinner("専門家が回答を考えています..."):
            response_health = llm(health_messages)
        st.success("回答が届きました！")
        st.write(response_health.content)

elif selected_item == "旅行の専門家":
    input_message_travel = st.text_input(label="旅行に関する質問を入力してください。")

    travel_messages = [
        SystemMessage(content="あなたは旅行の専門家です。旅行に関する質問に答えてください。"),
        HumanMessage(content=input_message_travel)
    ]
    if st.button("送信", key="travel"):
        with st.spinner("専門家が回答を考えています..."):
            response_travel = llm(travel_messages)
        st.success("回答が届きました！")
        st.write(response_travel.content)
