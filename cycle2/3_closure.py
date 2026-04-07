def make_multiplier(n):
    def multiply(x):
        return x * n
    return multiply

double = make_multiplier(2)
print(double)       # what does this print?
print(double(5))    # what does this print?

def make_greeter(greeting):
    def greet(name):
        return f"{greeting}, {name}!"
    return greet 
hello = make_greeter("Hello")
hey = make_greeter("Hey")

print(hello("Davis"))
print(hey("Davis"))

def make_discount(percent):
    def prices(price):
        return price -(price * percent / 100)
    return prices
ten_percent = make_discount(10)
twenty_percent = make_discount(20)
print(ten_percent(100))

def make_multiplier(n):
    def multiply (x):
        return x * n
    return multiply
double = make_multiplier(2)
triple = make_multiplier(3)
print(double(8))
print(triple(5))

def make_adder(n):
    def addition(x):
        return x + n
    return addition
add5= make_adder(5)              
add10= make_adder(10)
print(add5(3))
print(add10(3))

def make_greeting(greeting, punctuation):
    def greet(name):
        return f"{greeting} {name}{punctuation}"
    return greet
formal = make_greeting("Hello",".")
informal = make_greeting("Hey","!")
print(formal("James"))
print(informal("John"))