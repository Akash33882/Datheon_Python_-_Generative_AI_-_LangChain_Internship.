
from tools import calculator

# Test 1: Addition
result1 = calculator.invoke({
    "a": 10,
    "b": 20,
    "operation": "add"
})

print("Addition:", result1)

# Test 2: Multiplication
result2 = calculator.invoke({
    "a": 12,
    "b": 20,
    "operation": "multiply"
})

print("Multiplication:", result2)

# Test 3: Division
result3 = calculator.invoke({
    "a": 100,
    "b": 2,
    "operation": "divide"
})

print("Division:", result3)
