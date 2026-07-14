import os

from dotenv import load_dotenv

from langchain_groq import ChatGroq

load_dotenv("config/.env")


class GroqClient:

    def __init__(self):

        self.client = ChatGroq(

            groq_api_key=os.getenv("GROQ_API_KEY"),

            model=os.getenv("LLM_MODEL"),

            temperature=0.2

        )

    def invoke(self, prompt):

        return self.client.invoke(prompt)