from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI

model = ChatOpenAI(
    model="anthropic/claude-3.5-sonnet",
    temperature=1.0
)

try:
    response = model.invoke("What's the capital of the Moon?")
    print("SUCCESS:", response.content)
except Exception as e:
    print(f"ERROR: {type(e).__name__}: {e}")
