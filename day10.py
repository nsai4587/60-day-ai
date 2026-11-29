from dotenv import load_dotenv
import anthropic 

load_dotenv()
client = anthropic.Anthropic()

note= "Pt seen 3/14, c/o mild headche x2 days, BP 128/82, no new meds, f/u in 2 wks"

def ask(messages, system= "You are a helpful assistant."):
    response = client.messages.create(
        model= "claude-haiku-5-5",
        max_tokens= 150,
        system= system,
        messages= messages, 
        
    )
    for block in response.content:
        if block.type =="text":
            return block.text 


rules = ("you are a clinical data coordinator. summarise visit notes in exactly one line, "
         "in this format: Date | Symptom | Vitals | Follow-up. "
         "Write 'missing' for anything not in the note. No extra words."
)


# Prompt A: plain request
a= ask([{"role": "user", "content":"Summarise this visit note: " + note}])

# Promt B: with a system promt 
b= ask([{"role": "user", "content": note}], system= rules)

#promt C: system prompt plus two examples 
example= [
    {"role": "user", "content": "Pt seen 2/02, c/0 nausea, BP 118/76, f.u 1 wk"}, 
    {"role": "assistant", "content": "02/02 | Nausea | BP 118/76 | 1 week"},
    {"role": "user", "content": "Visit 2/09, fatigue reported, f/u next month"},
    {"role": "assistant", "content": "02/09 | Fatigue | missing | 1 month"}, 
    {"role": "user", "content": note}, 
]

c= ask(example, system=rules)

print("A (plain):\n", a, "\n")
print("B (system pront):\n", b, "\n")
print("C(system prompt + examples):\n", c)