import sys

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero!"
    return a / b

def calc(expression):
    """Simple calculator that evaluates basic math"""
    try:
        if '+' in expression:
            a, b = map(float, expression.split('+'))
            return add(a, b)
        elif '-' in expression:
            a, b = map(float, expression.split('-'))
            return subtract(a, b)
        elif '*' in expression:
            a, b = map(float, expression.split('*'))
            return multiply(a, b)
        elif '/' in expression:
            a, b = map(float, expression.split('/'))
            return divide(a, b)
        else:
            return float(expression)
    except:
        return "Invalid expression! Use: 5+3, 10-2, 4*6, 20/4"

def run_calc_ui():
    """Interactive calculator UI"""
    print("🧮 Available operations: +, -, *, /")
    print("Examples: popeye_voodoo.calc('5+3') or just type math expressions")
    print()
    
    while True:
        try:
            expr = input("Enter math (or 'exit'): ").strip()
            if expr.lower() == 'exit':
                print("👋 Thanks for using Popeye Voodoo Calculator!")
                sys.exit(0)
            
            result = calc(expr)
            print(f"Result: {result}\n")
            
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            sys.exit(0)
        except Exception as e:
            print(f"Error: {e}\n")