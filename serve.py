from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langserve import add_routes
from dotenv import load_dotenv


load_dotenv()


system_template = "Translate the following into {language}:"
prompt_template = ChatPromptTemplate.from_messages([
    ('system', system_template),
    ('user', '{text}')
])


model = ChatOpenAI(model="qpt-4", temperature=0.1)


parser = StrOutputParser()


chain = prompt_template | model | parser



app = FastAPI(
  title="Translator App!",
  version="1.0.0",
  description="Translation Chat Bot",
)


add_routes(
    app,
    chain,
    path="/chain",
)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)