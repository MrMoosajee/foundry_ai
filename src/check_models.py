import os
from dotenv import load_dotenv
import google.generativeai as genai

# 1. Load the Key
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("❌ Error: GOOGLE_API_KEY not found in .env")
    exit()

# 2. Configure the Driver
genai.configure(api_key=api_key)

print("📡 Contacting Google AI Studio...")
print("="*40)

try:
    # 3. List Available Models
    print(f"{'MODEL ID':<30} | {'DISPLAY NAME'}")
    print("-" * 50)
    
    found_any = False
    for m in genai.list_models():
        # We only care about models that can generate content (chat)
        if 'generateContent' in m.supported_generation_methods:
            print(f"{m.name:<30} | {m.display_name}")
            found_any = True
            
    if not found_any:
        print("⚠️ No chat models found. Your API key might be restricted.")

except Exception as e:
    print(f"❌ Connection Failed: {e}")

print("="*40)
