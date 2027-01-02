"""Tests for the planner functions. Run with: python3 tests.py"""
from dect import Needle_Areas, Patterns
from functions import (
    binary_check,
    draw_pattern,
    find_best_needle,
    find_max_canvas,
    how_much_yarn,
    pattern_yarn,
)


def run_tests():
    """
    Checks the main functions with normal and edge cases.
    Gets: nothing.
    Returns: nothing. Stops with an AssertionError if a test fails.
    Changes: nothing. Prints a message if all the tests pass.
    """
    # pattern_yarn: cm in one unit
    assert round(pattern_yarn("diamond"), 1) == 273.2
    assert round(pattern_yarn("waves"), 1) == 257.4
    assert round(pattern_yarn("leaves"), 1) == 291.0
    assert round(pattern_yarn("flowers"), 1) == 197.8

    # find_best_needle
    assert find_best_needle(1.46, Needle_Areas) == "3.5mm"
    assert find_best_needle(1.2, Needle_Areas) == "3.0mm"           # edge: exactly equal
    assert find_best_needle(0.5, Needle_Areas) == "2.5mm"           # edge: no needle fits
    assert find_best_needle(float("inf"), Needle_Areas) == "5.0mm"  # edge: no yarn limit

    # binary_check: smallest key >= target
    options = {-5: "a", 3: "b", 10: "c"}
    assert binary_check(options, 0) == "b"
    assert binary_check(options, 10) == "c"     # edge: exactly equal
    assert binary_check(options, 11) is None    # edge: no key is big enough

    # find_max_canvas: one unit costs 100 cm here, to keep the numbers simple
    assert find_max_canvas("diamond", 450, 2, 2, 100) == (400, 36, 20)
    assert find_max_canvas("diamond", 250, 1, 3, 100) == (200, 18, 20)
    assert find_max_canvas("diamond", 100, 2, 2, 100) == (100, 18, 10)  # edge: exactly one unit
    assert find_max_canvas("diamond", 1000, 2, 2, 100) == (400, 36, 20)  # edge: more yarn than needed

    # how_much_yarn
    base = pattern_yarn("diamond")
    yarn, rows, cols = how_much_yarn("diamond", base, 400, 18, 10, "3.5mm")
    assert (round(yarn, 1), rows, cols) == (382.5, 18, 10)
    yarn, rows, cols = how_much_yarn("diamond", base, 1600, 36, 20, "3.5mm")
    assert (round(yarn, 1), rows, cols) == (1529.9, 36, 20)
    yarn, rows, cols = how_much_yarn("diamond", base, 400, 18, 20, "2.5mm")
    assert (round(yarn, 1), rows, cols) == (273.2, 18, 10)  # edge: canvas is reduced

    # draw_pattern
    grid = Patterns["diamond"]["grid"]
    assert draw_pattern("diamond", 18, 10) == list(grid)
    assert draw_pattern("diamond", 36, 20)[19] == grid[1] + grid[1]  # the pattern repeats
    assert draw_pattern("diamond", 0, 0) == []                       # edge: empty canvas

    print("All tests passed!")


if __name__ == "__main__":
    run_tests()
