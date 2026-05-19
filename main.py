from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import uvicorn

app = FastAPI()


class CalcRequest(BaseModel):
    a: float
    op: str
    b: float


@app.post("/api/calc")
def calculate(req: CalcRequest):
    if req.op == "+":
        result = req.a + req.b
    elif req.op == "-":
        result = req.a - req.b
    elif req.op == "*":
        result = req.a * req.b
    elif req.op == "/":
        if req.b == 0:
            raise HTTPException(status_code=400, detail="Division by zero")
        result = req.a / req.b
    else:
        raise HTTPException(status_code=400, detail=f"Unknown operator: {req.op}")

    return {"result": result}


app.mount("/", StaticFiles(directory="static", html=True), name="static")


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
