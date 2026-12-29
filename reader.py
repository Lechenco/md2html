
from typing import Tuple


def readMarkdownFile(file_path: str) -> Tuple[dict, str]:
    md_file = ""
    with open(file_path) as file:
        md_file = file.read()

    return extractMetadata(md_file)

def readCSSFile(file_path: str) -> str:
    css_file = ""
    with open(file_path) as file :
        css_file = file.read()
    return css_file.replace("\n", "")

def extractMetadata(md_file: str) -> Tuple[dict, str]:

    if not md_file.startswith("---"):
        return {}, md_file
    
    end = md_file.index("\n---", 3)
    fm_raw = md_file[3:end].strip()
    content = md_file[end + 4:].lstrip("\n")
    
    metadata = {}
    for line in fm_raw.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, _, value = line.partition(":")
        metadata[key.strip()] = value.strip()

    return metadata, content
