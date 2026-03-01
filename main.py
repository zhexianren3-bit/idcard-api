from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def root(): return {"msg": "身份证API"}
@app.get("/info")
def info(id: str = ""):
    return {"success": True, "area": "北京市", "gender": "男"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
