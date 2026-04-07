import logging
class AuthError(Exception):
    pass
class TokenError(Exception):
    pass

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# terminal handler
console = logging.StreamHandler()
console.setLevel(logging.DEBUG)

# file handler
file = logging.FileHandler("auth.log")
file.setLevel(logging.DEBUG)

# format for both
formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
console.setFormatter(formatter)
file.setFormatter(formatter)

logger.addHandler(console)
logger.addHandler(file)

from contextlib import contextmanager
import random
@contextmanager
def auth_session(username):
    logger.info(f"session started for: {username}")
    success = False
    try:
        yield
        success = True
    except Exception:
        logger.error(f"Session terminated: {username}")
    finally:
        if success:
            logger.info(f"Session closed: {username}")

def validate_credentials(username, password):
    if not username:
        raise AuthError("Username cannot be empty")
    logger.info("Correct Username")
    if len(password) < 8:
        raise AuthError("Password cannot be shorter than 8 characters")
    logger.info("Correct Password")
def generate_token():
    return str(random.randint(100000,999999))

def verify_token(input_token, real_token):
   if input_token == real_token:
       logger.info(f"successful login {input_token}")
   else:
       raise TokenError("Invalid Code")
   
def run_auth(username, password):
    with auth_session(username):
        validate_credentials(username, password)
        token = generate_token()
        logger.info(f"token generated: {token}")
        return token

token = run_auth("davis", "secure123")         # generates token
verify_token(token, token)                     # success — same token
run_auth("", "secure123")                      # empty username
run_auth("davis", "short")                     # short password
try:
    verify_token("000000", token)              # wrong token
except TokenError as e:
    logger.error(f"Token failed: {e}")

