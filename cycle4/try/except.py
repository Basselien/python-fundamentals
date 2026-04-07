from ast import Pass


def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Error: You can't divide by zero.")
        return None
    except ValueError:
        print("Error: Please provide numbers only.")
        return None
print(safe_divide(10,2))

try:
    int("abc")
except ValueError:
    print("whats wrong with you?")

try:
    open("fakefile.txt")
except OSError:
    print("caught with OSError")

try:
    open("fakefile.txt")
except FileNotFoundError:
    print("caught with FileNotFoundError")

def read_file(path):
    try:
        open(path)
    except FileNotFoundError:
        return "File not found"
    except PermissionError:
        return "Access Denied"
    except OSError:
        return "file system error"

print(read_file("fakefile.txt"))

data = {"timeout": "30"}


class ConfigError(Exception):
        pass
def load_config(data: dict):
    try:
        api_key = data["api_key"]    # could raise KeyError
    except KeyError as e:
        raise ConfigError("Config is missing api_key") from e
    
class ConfigError(Exception):
    pass

def load_config(data: dict):
    try:
        api_key = data["api_key"]
    except KeyError as e:
        raise ConfigError("Config is missing api_key") from e
    try:
        timeout = int(data["timeout"])
    except ValueError as e:
        raise ConfigError("Invalid timeout value") from e

try:
    print(load_config({"api_key": "abc123", "timeout": "30"}))
except ConfigError as e:
    print(f"ConfigError: {e}")

try:
    print(load_config({"timeout": "30"}))
except ConfigError as e:
    print(f"ConfigError: {e}")

try:
    print(load_config({"api_key": "abc123", "timeout": "bad"}))
except ConfigError as e:
    print(f"ConfigError: {e}")

import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

logger.info("Script started")
logger.warning("Something looks off")
logger.error("Something broke")

import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.StreamHandler(),           # prints to terminal
        logging.FileHandler("app.log")     # writes to file
    ]
)
logger = logging.getLogger(__name__)

logger.info("Script started")
logger.warning("Something looks off")
logger.error("Something broke")

import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# terminal handler
console = logging.StreamHandler()
console.setLevel(logging.DEBUG)

# file handler
file = logging.FileHandler("app.log")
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