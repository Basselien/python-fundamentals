from pathlib import Path
from typing import IO
from Consolidation7.exceptions import PipelineError

def open_file(path: Path, mode: str = 'r') -> IO:
    """
    Open a file and return the file object.

    Raises PipelineError on FileNotFoundError or PermissionError.
    Uses newline='' only in read mode (required for csv.DictReader).
    """
    try:
        if mode == 'r':
            return open(path, mode, newline="", encoding="utf-8")
        return open(path, mode, encoding="utf-8")
    except FileNotFoundError:
        raise PipelineError(f"File not found: {path}")
    except PermissionError:
        raise PipelineError(f"Permission denied: {path}")
    