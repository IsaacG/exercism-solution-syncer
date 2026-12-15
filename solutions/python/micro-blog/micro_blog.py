import itertools
import unicodedata

def truncate(data: str) -> str:
    return "".join(itertools.islice(unicodedata.iter_graphemes(data), 5))
