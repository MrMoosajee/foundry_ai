from langchain_ollama import ChatOllama
import requests

print("1. Testing raw connection to Ollama...")
try:
    response = requests.get("http://localhost:11434/")
    if response.status_code == 200:
        print("✅ Ollama Server is UP and reachable.")
    else:
        print(f"❌ Ollama reachable but returned: {response.status_code}")
except Exception as e:
    print(f"❌ Connection Failed: {e}")
    exit()

print("\n2. Testing Model Inference (llama3.2:latest)...")
try:
    llm = ChatOllama(
        model="llama3.2:latest",  # Using the explicit tag
        temperature=0.1,
        base_url="http://localhost:11434"
    )
    result = llm.invoke("Reply with exactly one word: 'Connected'.")
    print(f"✅ Success! Model replied: {result.content}")
except Exception as e:
    print(f"❌ Model Inference Failed: {e}")
