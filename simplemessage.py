from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI

load_dotenv()



model = ChatOpenAI(temperature=0.1)
messages = [
    SystemMessage(content="translate the following from English to Spanish"),
    HumanMessage(content="Hi, my name is Zehra"),
]

if __name__ == "__main__":
    response = model.invoke(messages)
    print(response)
    print(response.content) #without metadata, only response
