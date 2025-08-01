
from dotenv import load_dotenv
from langchain.chains.summarize.map_reduce_prompt import prompt_template
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()


model = ChatOpenAI(temperature=0.1)


system_prompt = "Translate the following into {language}:"
prompt_template = ChatPromptTemplate.from_messages(
    [
    ("system", system_prompt), ("user", "{text}")
    ]
)


parser = StrOutputParser()

chain = prompt_template | model | parser


if __name__ == "__main__":
    print(chain.invoke({"language": "italian", "text": "Hello World"}))

