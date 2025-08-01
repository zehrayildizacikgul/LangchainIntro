
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser

load_dotenv()



model = ChatOpenAI(temperature=0.1)
messages = [
    SystemMessage(content="translate the following from English to Spanish"),
    HumanMessage(content="Hi!"),
]

parser = StrOutputParser()

chain = model | parser
response = model.invoke(messages)

if __name__ == "__main__":
    print(chain.invoke(messages))

