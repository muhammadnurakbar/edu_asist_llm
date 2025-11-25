# agent.py
from langchain.chat_models import ChatOpenAI
from langchain.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate
from langchain.schema import HumanMessage, SystemMessage
import os

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def get_response_from_agent(user_message, system_prompt, temperature=0.2, model="gpt-4o-mini", memory=None, session_id="anon"):
    """
    Simple wrapper: build prompt + call LLM. Memory is optional.
    """
    # Build system + user messages
    system_msg = SystemMessage(content=system_prompt)
    # include short memory if present
    mem_text = ""
    if memory:
        recent_ctx = memory.get_recent(session_id)
        if recent_ctx:
            mem_text = "\nRecent context:\n" + recent_ctx

    prompt = f"{mem_text}\nUser: {user_message}\nAssistant: Provide a clear and concise answer. If step-by-step solution needed, show steps."

    # instantiate model (LangChain ChatOpenAI example)
    llm = ChatOpenAI(model=model, temperature=temperature, openai_api_key=OPENAI_API_KEY)

    response = llm([system_msg, HumanMessage(content=prompt)])
    text = response.content

    # Save memory if available
    if memory:
        memory.add_message(session_id, "user", user_message)
        memory.add_message(session_id, "assistant", text)

    return text