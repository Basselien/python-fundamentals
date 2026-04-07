def safe_divide(a, b):
    try: 
        result = a / b
        return result
    except ZeroDivisionError:
        return "Error: cannot divide by zero"
    except TypeError:
        return "input must be numbers"
print(safe_divide(10, 2))   
print(safe_divide(10, 0))    
print(safe_divide(10, "2"))
    
def safe_convert(value):
    try:
        conversion = int(value)
        return conversion
    except ValueError:
        return "Error: cannot convert to int"
    except TypeError:
        return "Error: wrong type"
    finally:
        print("Conversion attempted")

print(safe_convert("42"))
print(safe_convert("abc"))
print(safe_convert(None))



class InvalidAgeError(Exception):
    pass

def validate_age(age):
    if age < 0 or age > 150:
        raise InvalidAgeError("Age out of bounds")
    return "Valid age"

try:
    print(validate_age(25))
    print(validate_age(-1))
except InvalidAgeError as e:
    print(e)

raw_values = ["42", "hello", "18", None, "7", "abc", "99"]

def parse_numbers(raw_values):
    parse = []
    for raw in raw_values:
        try:
            number = int(raw)
            parse.append(number)
        except ValueError:
            pass
        except TypeError:
            pass
    return parse
print(parse_numbers(raw_values))
        
