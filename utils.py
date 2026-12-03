import os
from pathlib import Path

def getPath(p) -> str:
    if p is None:
        return None
    return str(Path(p).resolve())

def getRelativePath(starts, ends) -> str:
    s = starts
    if not os.path.isdir(s):
        s = os.path.dirname(s)
    res = os.path.relpath(ends, s)

    return res

