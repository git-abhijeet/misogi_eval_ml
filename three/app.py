from fastapi import FastAPI
from ollama import chat, ChatResponse

app = FastAPI()


MODEL="llama3.1:latest"

@app.get("/")
async def read_root():
    return {"Hello": "World"}

# To run the app, use the command:
# uvicorn three.app:app --reload

# Build a FastAPI service exposing the following endpoints:
# /health → Returns service health.
# /generate → Accepts a text prompt and returns a generated response from the LLM backend.



@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.post("/generate")
async def generate_response(prompt: str):
    try:
        print("🐍 [app.py:28] ▶", prompt)
    
        print(f"Using model: {MODEL}")

        # payload = {
        #     'model': MODEL,
        #     'message': [{'role': 'user', 'content': 'Why is the sky blue?'}],
        # }

        # from ollama import chat
        # from ollama import ChatResponse

        response: ChatResponse = chat(model=MODEL, messages=[
        {
            'role': 'user',
            # 'content': 'explain attention mechanish in transformers?',
            'content': prompt,
        },
        ])
        print(response['message']['content'])
        # or access fields directly from the response object
        print(response.message.content)
        
        
        
        # payload = {
        #     "model": MODEL,
        #     "prompt": prompt,
        #     "max_tokens": 512,
        #     "temperature": 0.7,
        #     "top_p": 0.9,
        #     "n": 1,
        #     "stop": None,
        # }

        # response = chat(payload)
        # print(f"Response: {response}")
        
        
        # Call the LLM backend with the prompt and return the response
        return {"response": response.message.content}
    except Exception as e:
        print(f"Error: {e}")
        return {"error": str(e)}