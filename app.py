from dotenv import load_dotenv
import os
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

print("Step 1: Loading data")

with open("data/sample.txt", "r") as f:
    context = f.read()

print("Step 2: Ready for query")

query = input("Ask something: ")

print("Step 3: Generating answer")

response = client.models.generate_content(
    model="gemini-1.5-flash",
    contents=f"Context:\n{context}\n\nQuestion:\n{query}"
)

print("\nAnswer:")
print(response.text)