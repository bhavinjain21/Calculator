def add(Num1: float, Num2: float) -> float :
    return Num1 + Num2

def sub(Num1: float, Num2: float) -> float :
    return Num1 - Num2

def mul(Num1: float, Num2: float) -> float :
    return Num1 * Num2

def div(Num1: float, Num2: float) -> float :
    if Num2 == 0:
        raise ZeroDivisionError ("Cannot divide by 0")
    return Num1 / Num2