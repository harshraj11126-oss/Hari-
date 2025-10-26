# simple_calc.py
# Usage: python simple_calc.py
def add(a,b): return a+b
def sub(a,b): return a-b
def mul(a,b): return a*b
def div(a,b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a/b

ops = {'+': add, '-': sub, '*': mul, '/': div}

def main():
    a = float(input("First number: "))
    op = input("Operator (+ - * /): ").strip()
    b = float(input("Second number: "))
    if op not in ops:
        print("Unknown operator")
        return
    print("Result:", ops[op](a,b))
