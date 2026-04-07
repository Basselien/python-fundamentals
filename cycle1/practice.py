def clean_data(raw:str) -> str:
    raw = raw.strip()
    parts = raw.split(",")
    cleaned = []
    for part in parts:
        part = part.strip()
        part = part.lower()
        cleaned.append(part)
    return cleaned

print(clean_data("  JOHN DAVIS , 25 , london  "))


def format_username(full_name):
    name = full_name.strip()     
    name = name.lower()           
    name = name.replace(" ", "_") 
    return name
print(format_username("  JOHN DAVIS "))

def parse_csv_row(row):
    parts = row.split(",")
    try:
        age = int(parts[3].strip())
    except ValueError:
        return None
    
    return {
        "name" : parts[0].strip().lower(),
        "email" : parts[1].strip().lower(),
        "city" : parts[2].strip().lower(),
        "age" : age
    }

print(parse_csv_row("  John Davis , john@email.com , LONDON , 25  "))
print(parse_csv_row("  John Davis , john@email.com , LONDON , abc  "))


