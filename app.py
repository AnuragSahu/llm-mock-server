from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import random
import asyncio

app = FastAPI(title="Mock LLM Provider")

class CompletionRequest(BaseModel):
    model: str
    messages: list[dict]  # Simulating OpenAI-style chat format

class CompletionResponse(BaseModel):
    choices: list
    usage: dict

@app.post("/v1/chat/completions", response_model=CompletionResponse)
async def get_completion(req: CompletionRequest):
    if not req.messages:
        raise HTTPException(status_code=400, detail="Missing messages")

    # Simulate latency
    await asyncio.sleep(random.uniform(0.2, 0.5))

    # Extract prompt content
    last_prompt = req.messages[-1]["content"]
    fake_reply = f"This is the reply for : {last_prompt[:50]}..."

    prompt_tokens = len(last_prompt.split())
    completion_tokens = 20
    total_tokens = prompt_tokens + completion_tokens

    return {
        "choices": [
            {
                "message": {
                    "role": "assistant",
                    "content": fake_reply
                }
            }
        ],
        "usage": {
            "prompt_tokens": prompt_tokens,
            "completion_tokens": completion_tokens,
            "total_tokens": total_tokens
        }
    }
