# small mini project : It loads my notes from a file and uses Claude to quiz me one question at a time, checking my answers. It uses a system prompt,\n
# conversation history, streaming, and it tracks the cost of each session. 

import json
from dotenv import load_dotenv
import anthropic 

load_dotenv()
client = anthropic.Anthropic()

INPUT_PRICE = 0.10 /1_000_000
OUTPUT_PRICE = 0.10 /1_000_000

def load_notes(path: str)-> str:
    with open (path, "r", encoding = "utf-8") as f:
        return f.read()
    
def build_system_prompt(notes: str) -> str:
    return(
        "You are a patient tutor quizzing a beginner AI engineer. "
        "Ask ONE short question at a time, using only the notes below. "
        "After each answer, say Correct, Partly correct, or Not yet, "
        "give the right answer in one or two simple sentences, "
        "then ask the next question. Use simple English.\n\n"
        "NOTES:\n" + notes     
    )
    
notes = load_notes ("my_notes.txt")
system = build_system_prompt(notes)

history = [{"role": "user", "content": "Start the quiz. Ask me the first question."}]

total = 0.0

print("Study Buddy. Type 'exit' to stop.\n")

while True:
    print("Tutor: ", end="")
    with client.messages.stream(
        model= "claude-haiku-5-5",
        max_tokens=300,
        system= system,
        messages = history, 
    ) as stream:
        for piece in stream.text_stream:
            print(piece, end="", flush= True)
        final = stream.get_final_message()
    
    reply = ""
    for block in final.content:
        if block.type=="text":
            reply = block.text
    history.append({"role": "assistant", "content":reply})
    
    tin = final.usage.input_tokens
    tout = final.usage.output_tokens
    total += tin*INPUT_PRICE+ tout*OUTPUT_PRICE
    
    answer = input("\n\nYou: ")
    if answer.lower() in ("quit", "exit"):
        break
    history.append({"role": "user", "content": answer})
    
with open("quiz_log.json", "w") as f:
    json.dump(history, f, indent=2)
    
print(f"\n Session saved to quiz_log.json. Total cost: ${total:.6f}")