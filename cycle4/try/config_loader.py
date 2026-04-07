import logging
from weakref import KeyedRef
class ConfigError(Exception):
    pass

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# terminal handler
console = logging.StreamHandler()
console.setLevel(logging.DEBUG)

# file handler
file = logging.FileHandler("audit.log")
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

def validate_config(config: dict):
    try:
        api_key = config["api_key"]
        logger.info(f"api_key validated: {api_key}")
    except KeyError as e:
        raise ConfigError("Config is missing api_key") from e
    try: 
        timeout = int(config["timeout"])
        logger.info(f"timeout value validated: {timeout}")
    except ValueError as e:
        raise ConfigError("Invalid timeout value") from e
    try:
        retries = config["retries"]
        if retries < 1 or retries > 10:
            raise ConfigError("retries must be between 1 and 10")
        if retries == 1 or retries == 10:
            logger.warning("retries is at boundary value")
        logger.info(f"retries validated: {retries}")
    except KeyError as e:
        raise ConfigError("retries must be between 1 and 10") from e
    
def run_config(config: dict):
    try:
        validate_config(config)
        logger.info("Config loaded successfully")
    except ConfigError as e:
        logger.error(str(e))
run_config({"api_key": "abc123", "timeout": "30", "retries": 5})
run_config({"timeout": "30", "retries": 5})           # missing api_key
run_config({"api_key": "abc123", "timeout": "bad", "retries": 5})  # bad timeout
run_config({"api_key": "abc123", "timeout": "30", "retries": 15})  # retries out of range