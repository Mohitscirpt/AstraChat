import os
from typing import TypedDict

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.7,
)

chat_history = []


class ChatState(TypedDict):
    question: str
    answer: str


def chatbot(state: ChatState):
    global chat_history

    chat_history.append(HumanMessage(content=state["question"]))

    response = llm.invoke(chat_history)

    # Extract text safely
    if hasattr(response, "text") and callable(response.text):
        answer = response.text()
    elif isinstance(response.content, str):
        answer = response.content
    elif isinstance(response.content, list):
        answer = ""
        for item in response.content:
            if isinstance(item, dict) and item.get("type") == "text":
                answer += item.get("text", "")
            else:
                answer += str(item)
    else:
        answer = str(response.content)

    chat_history.append(AIMessage(content=answer))

    return {
        "question": state["question"],
        "answer": answer,
    }