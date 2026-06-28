from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()
static_dir = Path(__file__).parent / "statistic"
app.mount("/statistic", StaticFiles(directory=static_dir), name="statistic")

@app.get("/", response_class=HTMLResponse)
async def read_root():
    index_file = static_dir / "index.html"
    return index_file.read_text(encoding="utf-8")

@app.get("/api/calc/")
async def calculate(op: str, x: float, y: float):
    operations = {
        "add": "+",
        "+": "+",
        "plus": "+",
        "subtract": "-",
        "-": "-",
        "minus": "-",
        "multiply": "*",
        "*": "*",
        "times": "*",
        "divide": "/",
        "/": "/",
        "div": "/",
        "percent": "%",
        "%": "%",
    }

    op_key = operations.get(op.lower())
    if not op_key:
        raise HTTPException(status_code=400, detail="Unsupported operation")

    if op_key == "+":
        result = x + y
    elif op_key == "-":
        result = x - y
    elif op_key == "*":
        result = x * y
    elif op_key == "/":
        if y == 0:
            raise HTTPException(status_code=400, detail="Division by zero is not allowed")
        result = x / y
    elif op_key == "%":
        result = x % y
    else:
        raise HTTPException(status_code=400, detail="Unsupported operation")

    return {"op": op, "x": x, "y": y, "result": result}

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("calculator:app", host="127.0.0.1", port=8000, reload=True)
