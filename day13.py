# cost and streaming!
from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic()

INPUT_PRICE = 0.10/1_000_000 # dollars per input token 
OUTPUT_PRICE = 0.50/1_000_000 # dollars per output token

def cost(tokens_in: int, tokens_out: int)-> float:
    return tokens_in*INPUT_PRICE + tokens_out*OUTPUT_PRICE

history= []
total = 0.0

print("Chat with Claude. Type 'quit' to stop.\n")

while True:
    user_text = input("You: ")
    if user_text.lower() =="quit":
        break
    
    history.append({"role": "user", "content": user_text})
    
    print("Claude: ", end="")
    with client.messages.stream(
        model="claude-haiku-5-5",
        max_tokens=300,
        system= "You are a friendly tutor. keep answers under 3 sentences.",
        messages = history,
    ) as stream:
        for piece in stream.text_stream:
            print(piece, end="", flush=True)
        final = stream.get_final_message()
        
    reply = ""
    for block in final.content:
        if block.type =="text":
            reply = block.text 
    history.append({"role": "assistant", "content": reply})
    
    tin = final.usage.input_tokens
    tout = final.usage.output_tokens
    turn_cost = cost(tin, tout)
    total = total+turn_cost
    print(f"\n(in: {tin}, out: {tout}, this turn: ${ turn_cost:.6f}, total: ${total:.6f})\n")
    
print(f"Conversation cost: ${total:.6f}")