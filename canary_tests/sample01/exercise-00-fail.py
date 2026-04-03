# Canary sample: wrong implementation (should fail test_calc_area)
# Uses addition instead of multiplication.


def calc_area(width, height):
    """Incorrect: adds instead of multiplies."""
    return width + height
