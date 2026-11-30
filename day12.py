from dotenv import load_dotenv
import anthropic

load_dotenv()
client= anthropic.Anthropic()

history= []

print("Chat with Claude. Type 'quit' to stop.\n")

while True:
    user_text = input("You: ")
    if user_text.lower()=="quit":
        break
    history.append({"role":"user", "content": user_text})
    
    response = client.messages.create(
        model= "claude-haiku-5-5",
        max_tokens = 300,
        system = "you are a friendly tutor. Keep ansers under 3 sentances.",
        messages= history,
    )
     
    reply =""
    for block in response.content:
        if block.type =="text":
            reply = block.text
    
    history.append ({"role": "assistant", "content": reply})
    print("Claude:", reply)
    print("(tokens in:", response.usage.input_tokens, ")\n")
    