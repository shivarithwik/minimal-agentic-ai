from langchain_core.language_models.chat_models import BaseChatModel
import os

def get_llm(model: str = "groq") -> BaseChatModel:
    
    if model == "groq":
        from langchain_groq import ChatGroq
        
        return ChatGroq(
            model="llama-3.1-8b-instant",   # ✅ MUST BE THIS
            temperature=0,
            api_key=os.getenv("GROQ_API_KEY")
        )
    
    else:
        raise ValueError("Unsupported model")