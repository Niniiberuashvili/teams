from ninja import Router

router = Router()

@router.get("/add")
def add(request, a: int, b: int):
    return {"operation": "add", "result": a + b}

@router.get("/subtract")
def subtract(request, a: int, b: int):
    return {"operation": "subtract", "result": a - b}

@router.get("/multiply")
def multiply(request, a: int, b: int):
    return {"operation": "multiply", "result": a * b}
