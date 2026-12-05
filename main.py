from fastapi import FastAPI

app = FastAPI(
    title="AI Engineer Starter",
    description="Reusable API template for AI projects",
    version="1.0.0",
)


@app.get("/")
def home():
    return {
        "message": "AI Engineer Starter is running",
        "status": "success",
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/chat")
def chat(query: str):
    return {
        "query": query,
        "answer": f"You asked: {query}",
        "model": "demo-model",
    }
