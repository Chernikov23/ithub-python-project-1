import re
import pathlib

def search(query: str, filepath: pathlib.Path, use_regex: bool = False) -> str:
    text = filepath.read_text(encoding='utf-8')
    if use_regex:
        matches = re.findall(query, text)
    else:
        matches = [m for m in text.split() if query in m]
        
    return f"Found {len(matches)} matches"