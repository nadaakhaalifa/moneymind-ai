from fastapi import FastAPI

from app.api.routes import auth, transactions

app = FastAPI(
    title="MoneyMind AI API",
    description="AI-powered personal finance operating system",
    version="1.0.0",
)

app.include_router(auth.router, prefix="/api/auth", tags=["Auth"])
app.include_router(transactions.router, prefix="/api/transactions", tags=["Transactions"])


@app.get("/")
def root():
    return {
        "message": "MoneyMind AI API is running"
    }