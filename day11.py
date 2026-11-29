from dotenv import load_dotenv
import anthropic 
from pydantic import BaseModel, ValidationError 

load_dotenv()
clinet= anthropic.Anthropic()

class Visit(BaseModel):
    date: str
    symptom: str
    systolic_bp: int | None 
    followup_weeks: int | None 
    oxygen_rate: int | None
    
    
rules = (
    "you extract data from clinical visit notes. "
    "Reply with only a JSON object and no other text. Use these keys: "
    "date (MM/DD), symptom, systolic_bp (number or null), followup_weeks (number or null), oxygen_rate (number or null)"
)

def ask(note: str)-> str:
    response = clinet.messages.create(
        model = "claude-haiku-5-5",
        max_tokens = 200,
        system = rules, 
        messages= [{"role": "user", "content": note}],
                    
    )
    for block in response.content:
        if block.type == "text":
            return block.text
        
note = "Pt seen 3/14, c/o mild headache x2 days, BP 128/82, no new meds, f/u in 2 wks oxygen_rate is 96"
raw = ask(note)
print("Raw answer:", raw)

try:
    visit = Visit.model_validate_json(raw)
    print("Valid!")
    print("Symtom:", visit.symptom)
    print("Top BP:", visit.systolic_bp)
    print("Follow-up in", visit.followup_weeks, "weeks")
    print("Oxygen_rate:", visit.oxygen_rate)
except ValidationError as error:
    print("Failed the check:")
    print(error)

print("\n---- Test with bad data -----")
bad = '{"date": "03/14", "symptom": "headache", "systolic_bp": "high", "oxygen_rate": "96"}'

try:
    Visit.model_validate_json(bad)
    print("valid!")
except ValidationError as error:
    print("Failed the check:")
    print(error)