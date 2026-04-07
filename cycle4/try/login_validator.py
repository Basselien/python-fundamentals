import logging
from weakref import KeyedRef
class LoginError(Exception):
    pass
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# terminal handler
console = logging.StreamHandler()
console.setLevel(logging.DEBUG)

# file handler
file = logging.FileHandler("login.log")
file.setLevel(logging.DEBUG)

# format for both
formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
console.setFormatter(formatter)
file.setFormatter(formatter)

logger.addHandler(console)
logger.addHandler(file)

logger.info("Script started")
logger.warning("Something looks off")
logger.error("Something broke")

def validate_login(credentials: dict):
    try:
        username = credentials["username"]
        logger.info(f"username valid: {username}")
    except KeyError as e:
        raise LoginError("INCORRECT USERNAME!!!") from e
    try:
        password = credentials["password"]
        logger.info(f"password validated: {password}")
    except KeyError as e:
        raise LoginError("INCORRECT PASSWORD!!!") from e
    try:
        password = credentials["password"]
        logger.info(f"password in range: {password}")
        if len(password) < 8:
            raise LoginError("password too fucking short dickhead")
    except KeyError as e:
         raise LoginError("password too fucking short dickhead")
    try: 
        age = int(credentials["age"])
        logger.info(f"correct input: {age}")
    except ValueError as e:
        raise LoginError("Not a number dickhead")
    try:
        age = int(credentials["age"])
        if age < 18 or age > 100:
            raise LoginError("out of range bozo")
        if age == 18:
            logger.warning("age is at boundary value")
        logger.info(f"age in range: {age}")
    except ValueError as e:
         raise LoginError("out of range bozo")

def run_login(credentials: dict):
    try: 
        validate_login(credentials)
        logger.info("credentials loaded successfully")
    except LoginError as e:
        logger.error(str(e))
run_login({"username": "davis", "password": "secure123", "age": "25"})
run_login({"password": "secure123", "age": "25"})           # missing username
run_login({"username": "davis", "password": "short", "age": "25"})  # short password
run_login({"username": "davis", "password": "secure123", "age": "bad"})  # bad age
run_login({"username": "davis", "password": "secure123", "age": "150"})  # age out of range
run_login({"username": "davis", "password": "secure123", "age": "18"})   # boundary age
    




        

        
    

    