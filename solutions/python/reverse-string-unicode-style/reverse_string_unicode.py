import unicodedata

def reverse(text):
    graphemes = list(unicodedata.iter_graphemes(text))
    graphemes.reverse()
    return "".join(str(i) for i in graphemes)
