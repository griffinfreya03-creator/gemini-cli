import os
from openai import OpenAI
from pydantic import BaseModel, Field
from google.colab import userdata
from fastapi import FastAPI, HTTPException

# --- Pydantic Models ---
class PeacePlan(BaseModel):
    validation: str = Field(description="Empathic affirmation validating the parent's emotional experience.")
    teen_translation: str = Field(description="A psychological analysis of the teen's actions.")
    text_reply_script: str = Field(description="A de-escalating text message response.")
    in_person_script: str = Field(description="A script for face-to-face communication.")
    boundary_script: str = Field(description="Instructions for follow-up rules.")

class ParentInput(BaseModel):
    parent_input: str
    teen_mood_context: str

# --- Core Function ---
def generate_parent_peace_plan(parent_input: str, teen_mood_context: str):
    try:
        api_key = userdata.get("OPENAI_API_KEY")
    except Exception:
        api_key = os.environ.get("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("OPENAI_API_KEY not found. Please add it to Colab Secrets.")

    client = OpenAI(api_key=api_key)

    developer_instruction = (
        "You are an elite adolescent psychologist and family mediator. "
        "Your tone is deeply empathetic and tactical. Focus on de-escalation."
    )

    response = client.beta.chat.completions.parse(
        model="gpt-4o-mini",
        messages=[
            {"role": "developer", "content": developer_instruction},
            {"role": "user", "content": f"Context/Mood: {teen_mood_context}\nConflict: {parent_input}"}
        ],
        response_format=PeacePlan,
    )
    return response.choices[0].message.parsed

# --- FastAPI Setup ---
app = FastAPI()

@app.post("/generate_peace_plan")
async def generate_peace_plan_api(request_data: ParentInput):
    try:
        plan = generate_parent_peace_plan(
            parent_input=request_data.parent_input,
            teen_mood_context=request_data.teen_mood_context
        )
        return plan
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
