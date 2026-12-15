import itertools
import unicodedata

def truncate(data: str) -> str:
    return "".join(
        str(i)
        for i in itertools.islice(unicodedata.iter_graphemes(data), 5)
    ).strip()
