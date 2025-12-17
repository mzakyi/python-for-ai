def greet(name):
    return f"Hello, {name}!"
greet("Alice")

def check_weather(temp):
    if temp > 25:
        print("It's a hot day!")
    else:
        print("It's a bit chilly today.")
check_weather(30)
        

def calculate_total(price, tax_rate, discount):
    tax= price * tax_rate
    total = price + price + (tax_rate - discount)
    print(f"Total price is: ${total}")
    
calculate_total(100, 0.07, 5)   
    
def add_numbers(a, b):
    return a + b
add_numbers(5, 7)

def min_max(numbers):
    return f"The minimum is: {min(numbers)}, and the maximum is: {max(numbers)}"

min_max([3, 5, 1, 9, 2])