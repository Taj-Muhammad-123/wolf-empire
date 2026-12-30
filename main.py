from fastapi import FastAPI
app = FastAPI(title="Wolf EMPIRE lab")

@app.get("/")
def home():
    return {"status": "setup Complete!","Project":"WOLF EMPIRE"}