from dect import Needle_Areas, Patterns
from functions import (
    find_best_needle,
    how_much_yarn,
    pattern_yarn,
    draw_pattern,
)

while True:
    PatternCH = input("Enter pattern (diamond / waves / leaves / flowers), or 'q' to quit: ")
    if PatternCH == "q":
        break

    balls = int(input("How many yarn balls do you have? (1 ball = 400 cm): "))
    Yarnlim = balls * 400

    XCanvas = int(input("Canvas rows: "))
    YCanvas = int(input("Canvas cols: "))

    # How many whole pattern units fit in the canvas
    grid = Patterns[PatternCH]["grid"]
    units_down = XCanvas // len(grid)
    units_across = YCanvas // len(grid[0])

    if units_down == 0 or units_across == 0:
        print(f"Canvas is too small. The minimum is {len(grid)} rows x {len(grid[0])} cols.")
        continue

    # The thickest needle factor our yarn allows for these units
    base_yarn = pattern_yarn(PatternCH)
    canvas_yarn = units_down * units_across * base_yarn
    target_factor = Yarnlim / canvas_yarn
    Rneedle = find_best_needle(target_factor, Needle_Areas)

    # Canvas size rounded down to whole units
    Rrows = units_down * len(grid)
    Rcols = units_across * len(grid[0])

    YarnCheck, newRow, newCol = how_much_yarn(PatternCH, base_yarn, Yarnlim, Rrows, Rcols, Rneedle)
    if YarnCheck>0:
        print(f"chosen needle: {Rneedle} | Yarn used: {YarnCheck} cm")
        draw_pattern(PatternCH, newRow,newCol)
