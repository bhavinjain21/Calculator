from fastapi import FastAPI, HTTPException, status
import logging
import CalcOperations as cal
from fastapi.middleware.cors import CORSMiddleware

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("calc-fastapi")

app = FastAPI(title="Calculator API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/add")
def add(Num1 : float, Num2 : float):
    try:
        result = cal.add(Num1, Num2)
        logger.info(f"Addition: {Num1} + {Num2} = {result}")
        return {"result": result}
    except Exception as e:
        logger.error(f"Addition error: {e}", exc_info=True)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
@app.get("/subtract")
def sub(Num1 : float, Num2 : float):
    try:
        result = cal.sub(Num1, Num2)
        logger.info(f"Subtraction: {Num1} - {Num2} = {result}")
        return {"result": result}
    except Exception as e:
        logger.error(f"Subtraction error: {e}", exc_info=True)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
@app.get("/multiply")
def mul(Num1 : float, Num2 : float):
    try:
        result = cal.mul(Num1, Num2)
        logger.info(f"Multiplication: {Num1} * {Num2} = {result}")
        return {"result": result}
    except Exception as e:
        logger.error(f"Multiplication error: {e}", exc_info=True)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)

@app.get("/divide")
def div(Num1 : float, Num2 : float):
    try:
        result = cal.div(Num1, Num2)
        logger.info(f"Division: {Num1} / {Num2} = {result}")
        return {"result": result}
    except Exception as e:
        logger.error(f"Division error: {e}", exc_info=True)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)  
