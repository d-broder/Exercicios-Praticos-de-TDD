def classify_triangle(a: int, b: int, c: int) -> str:
    """Classify a triangle by its sides or return 'invalid'."""
    sides = [a, b, c]
    if any(side <= 0 for side in sides):
        return "invalid"

    x, y, z = sorted(sides)
    if x + y <= z:
        return "invalid"

    if a == b == c:
        return "equilatero"
    if a == b or a == c or b == c:
        return "isosceles"
    return "escaleno"
