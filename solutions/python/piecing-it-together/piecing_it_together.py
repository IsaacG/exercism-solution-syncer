def factors(pieces):
    for i in range(1, pieces + 1):
        if pieces % i == 0:
            yield (i, pieces // i, i / (pieces // i))


def jigsaw_data(puzzle):
    out = puzzle.copy()

    has = lambda *x: all(i in out for i in x)

    rules = [
        # pieces = rows * columns
        ("pieces", (lambda: has("rows", "columns")), (lambda: out["columns"] * out["rows"])),
        ("rows", (lambda: has("pieces", "columns")), (lambda: int(out["pieces"] / out["columns"]))),
        ("columns", (lambda: has("rows", "pieces")), (lambda: int(out["pieces"] / out["rows"]))),
        # square -> 1.0
        ("aspect_ratio", (lambda: out.get("format") == "square"), lambda: 1.0),
        # Set format
        ("format", (lambda: out.get("border") == 0), (lambda: "globe")),
        ("format", (lambda: has("aspect_ratio") and out.get("border")), (lambda: "portrait" if out["aspect_ratio"] < 1 else "landscape" if out["aspect_ratio"] > 1 else "square")),
        # Square: can tell values from one of rows, columns, pieces
        ("rows", (lambda: out.get("aspect_ratio") == 1 and has("columns")), (lambda: out["columns"])),
        ("columns", (lambda: out.get("aspect_ratio") == 1 and has("rows")), (lambda: out["rows"])),
        ("pieces", (lambda: out.get("aspect_ratio") == 1 and has("columns")), (lambda: out["columns"] ** 2)),
        ("rows", (lambda: out.get("aspect_ratio") == 1 and has("pieces")), (lambda: int(out["pieces"] ** 0.5))),
        # Use aspect ratio + pieces/row/column
        ("rows", (lambda: has("aspect_ratio", "pieces")), (lambda: next(r for c, r, a in factors(out["pieces"]) if a == out["aspect_ratio"]))),
        ("rows", (lambda: has("aspect_ratio", "inside") and out["aspect_ratio"] == 1.0), (lambda: next(r for c, r, a in factors(out["inside"]) if a == out["aspect_ratio"]) + 2)),
        ("rows", (lambda: has("aspect_ratio", "columns")), (lambda: int(out["columns"] / out["aspect_ratio"]))),
        ("columns", (lambda: has("aspect_ratio", "rows")), (lambda: int(out["rows"] * out["aspect_ratio"]))),
        ("aspect_ratio", (lambda: has("columns", "rows")), (lambda: out["columns"] / out["rows"])),
        # border vs inside
        ("border", (lambda: has("columns", "rows") and out.get("format") != "globe"), (lambda: (out["rows"] + out["columns"] - 2) * 2)),
        # pieces = border + inside
        ("inside", (lambda: has("pieces", "border")), (lambda: out["pieces"] - out["border"])),
        ("border", (lambda: has("pieces", "inside")), (lambda: out["pieces"] - out["inside"])),
        ("pieces", (lambda: has("border", "inside")), (lambda: out["border"] + out["inside"])),
        ("columns", (lambda: has("pieces", "border") and out.get("format") == "portrait"), (lambda: next(c for c, r, _ in factors(out["pieces"]) if (r + c - 2) * 2 == out["border"] and c < r))),
        ("rows", (lambda: has("pieces", "border") and out.get("format") == "landscape"), (lambda: next(r for c, r, _ in factors(out["pieces"]) if (r + c - 2) * 2 == out["border"] and c > r))),
        # globe?
        ("aspect_ratio", (lambda: out.get("border") == 0), (lambda: 1.0)),
    ]

    found = True
    while found:
        found = False
        for idx, (prop, predicate, action) in enumerate(rules, 1):
            if prop not in out and predicate():
                out[prop] = action()
                found = True

    if len(out) != 7:
        raise ValueError("Insufficient data")

    for idx, (prop, predicate, action) in enumerate(rules, 1):
        assert prop in out
        if predicate() and out[prop] != action():
            raise ValueError("Contradictory data")

    return out
