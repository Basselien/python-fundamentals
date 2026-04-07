with open("testfile.txt", "w") as f:
    f.write("Hello from context manager")

print("File closed automatically:", f.closed)

from contextlib import contextmanager
from sys import exception

@contextmanager
def managed_file(path):
    print("Opening file")
    f = open(path, "w")
    try:
        yield f
    finally:
        print("Closing file")
        f.close()

with managed_file("test.txt") as f:
    f.write("Hello!")
    print("Writing to file")

from contextlib import suppress

with suppress(FileNotFoundError):
    open("doesntexist.txt")

print("Script continues normally")

import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# terminal handler
console = logging.StreamHandler()
console.setLevel(logging.DEBUG)

# file handler
file = logging.FileHandler("context.log")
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


import os
from contextlib import suppress
@contextmanager
def managed_operation(name):
    print(f"Starting: {name}")
    success = False
    try:
        yield
        success = True
    except Exception:
       logger.error(f"Failed: {name}")
    finally:
        if success:
            logger.info(f"Completed: {name}")

with suppress(FileNotFoundError):
    os.remove("temp.txt")
    print("File was found and deleted.")

print("Execution continues smoothly!")
    



# success case
with managed_operation("data processing"):
    print("doing work")

# failure case
with managed_operation("bad operation"):
    raise ValueError("something went wrong")


