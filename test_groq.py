from src.ai.groq_client import GroqClient

client = GroqClient().get_client()

response = client.invoke("Hello! Please introduce yourself in one sentence.")

print(response.content)