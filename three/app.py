from fastapi import FastAPI
from ollama import chat, ChatResponse

app = FastAPI()


MODEL="llama3.1:latest"

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.post("/generate")
async def generate_response(prompt: str):
    try:
        print("🐍 [app.py:28] ▶", prompt)
    
        print(f"Using model: {MODEL}")

        response: ChatResponse = chat(model=MODEL, messages=[
        {
            'role': 'user',
            # 'content': 'explain attention mechanism in transformers?',
            'content': prompt,
        },
        ])
        print(response['message']['content'])
        print(response.message.content)
        
        
        
        return {"response": response.message.content}
    except Exception as e:
        print(f"Error: {e}")
        return {"error": str(e)}