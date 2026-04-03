# begin tests/test_results.py
#
# Assignment 020: calc_area(width, height) → width * height
# Prompt-only variant: student writes prompt.md, LLM generates exercise.py.

import math
import pathlib
import random
import sys

import pytest


random.seed()

PRIME_BELOW_100 = (
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
    53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
)


@pytest.fixture
def width() -> float:
    return (random.random() + 1e-5) * random.choice(PRIME_BELOW_100)


@pytest.fixture
def height() -> float:
    return (random.random() + 1e-5) * random.choice(PRIME_BELOW_100)


@pytest.fixture
def exercise_module(proj_folder: pathlib.Path):
    sys.path.insert(0, str(proj_folder))
    import exercise
    return exercise


@pytest.fixture
def result(exercise_module, width: float, height: float) -> float:
    return exercise_module.calc_area(width, height)


@pytest.fixture
def expected(width: float, height: float) -> float:
    return width * height


def test_calc_area(result: float, width: float, height: float, expected: float):
    assert math.isclose(result, expected, rel_tol=1e-6), (
        f"Your function returned {result} when given a width of {width} and a height of {height}.\n"
        f"함수 반환값: {result} 주어진 폭 {width} 높이 {height}.\n"
        f"The expected result (area) was {expected}.\n"
        f"예상되는 결과(면적): {expected}.\n"
        "Please double-check your calculations and ensure you're correctly multiplying the width and height.\n"
        "계산을 다시 확인하고 폭과 높이를 올바르게 곱하고 있는지 확인바랍니다."
    )


if "__main__" == __name__:
    pytest.main([__file__])

# end tests/test_results.py
