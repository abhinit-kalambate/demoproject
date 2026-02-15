from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "CI/CD Pipeline Trigger Test  🚀"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
