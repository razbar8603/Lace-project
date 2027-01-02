from dect import Needle_Areas, Patterns
from functions import (
    check_valid_pattern,
    check_number,
    find_best_needle,
    how_much_yarn,
    pattern_yarn,
    draw_pattern,
)

while True:
    PatternCH = check_valid_pattern()
    if PatternCH == "q":
        break

    balls = check_number("How many yarn balls do you have? (1 ball = 400 cm, 0 = no limit): ", 0)
    if balls == 0:
        Yarnlim = float("inf")  # no yarn yet, so there is no limit
    else:
        Yarnlim = balls * 400

    # The canvas must fit at least one whole pattern unit
    grid = Patterns[PatternCH]["grid"]
    XCanvas = check_number("Canvas rows: ", len(grid))
    YCanvas = check_number("Canvas cols: ", len(grid[0]))

    # How many whole pattern units fit in the canvas
    units_down = XCanvas // len(grid)
    units_across = YCanvas // len(grid[0])

    # The thickest needle factor our yarn allows for these units
    base_yarn = pattern_yarn(PatternCH)
    canvas_yarn = units_down * units_across * base_yarn
    target_factor = Yarnlim / canvas_yarn
    Rneedle = find_best_needle(target_factor, Needle_Areas)

    # Canvas size rounded down to whole units
    Rrows = units_down * len(grid)
    Rcols = units_across * len(grid[0])

    YarnCheck, newRow, newCol = how_much_yarn(PatternCH, base_yarn, Yarnlim, Rrows, Rcols, Rneedle)
    print(f"chosen needle: {Rneedle} | Yarn used: {YarnCheck} cm")
    draw_pattern(PatternCH, newRow,newCol)

