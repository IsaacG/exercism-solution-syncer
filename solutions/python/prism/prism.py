import math


def hits(ax, ay, bx, by, angle):
    dx, dy = bx - ax, by - ay
    r = math.hypot(dx, dy)
    rad = math.radians(angle)
    return abs(math.sin(rad) * r - dy) < 0.1 and abs(math.cos(rad) * r - dx) < 0.1


def find_sequence(start, prisms):
    x, y, angle = (start[i] for i in ["x", "y", "angle"])
    h = [p for p in prisms if hits(x, y, p["x"], p["y"], angle)]
    seen = set()
    seq = []
    while h:
        p = min(h, key=lambda p: math.hypot(x - p["x"], y - p["y"]))
        x = p["x"]
        y = p["y"]
        angle += p["angle"]
        if (x, y, angle) in seen:
            break
        seen.add((x, y, angle))
        seq.append(p["id"])
        h = [p for p in prisms if (x, y) != (p["x"], p["y"]) and hits(x, y, p["x"], p["y"], angle)]
    return seq