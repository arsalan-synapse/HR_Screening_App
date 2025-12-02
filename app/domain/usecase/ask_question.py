from langchain.chat_models import ChatOpenAI
# from langchain import LangChain
from langchain.schema import HumanMessage
from langchain.llms import OpenAI
from langchain.callbacks.streaming_stdout import StreamingStdOutCallbackHandler
from app.infra.config import settings

# llm = LangChain(api_key= settings.OPENAI_API_KEY)

llm = OpenAI(openai_api_key=settings.OPENAI_API_KEY)

def ask_question_usecase(message: str) -> str:
    chat = ChatOpenAI(
        callbacks= [StreamingStdOutCallbackHandler()], temperature=0, openai_api_key=settings.OPENAI_API_KEY
    )
    # print('llm----->',llm.invoke(message))
    # print('chat---->',chat.invoke(message))
    # print(chat(HumanMessage(content=message)))
    
    
    return llm.invoke(message)