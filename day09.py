# First API key call made in Claude API 
from dotenv import load_dotenv
import anthropic

load_dotenv()

client = anthropic.Anthropic()

response = client.messages.create(
    model= "claude-haiku-5-5",
    max_tokens= 200, 
    messages=[{"role":"user",  "content": "Hi"}]
)

print(response.content[0].text)
print("Tokens in:", response.usage.input_tokens)
print("Tokens out:", response.usage.output_tokens )
