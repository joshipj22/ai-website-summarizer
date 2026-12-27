#basic LLM api calll that coonects to Groq's API model using the OpenAI compatible client.
#sends a systems prompt -telling AI how to behave in conunction with...
#  a user message- asking info to the model and prints the AI response.
import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
# point the SAME client at Groq instead of OpenAI 
##i.e. putting a wrapper of openAI over Groq
####so that u can use openAI syntax without compatibility issues
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",        # a free Llama model on Groq
    messages=[
        {"role": "system", "content": "You are a witty travel guide."},
        {"role": "user",   "content": "Suggest one thing to do in Bangalore."},
    ],
)

print(response.choices[0].message.content)