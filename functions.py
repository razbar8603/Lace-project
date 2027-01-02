from dect import Patterns, Stitch_CM, Needle_Areas


def check_valid_pattern():
    """
    Asks the user for a pattern name until it is valid.
    Gets: nothing (reads from the user).
    Returns: the pattern name, or 'q' to quit.
    Changes: nothing. Prints a message on a wrong name.
    """
    while True:
        name = input("Enter pattern (diamond / waves / leaves / flowers), or 'q' to quit: ")
        if name == "q" or name in Patterns:
            return name
        print("Unknown pattern. Please choose one from the list.")


def check_number(message, minimum):
    """
    Asks the user for a whole number until it is valid.
    Gets: message (the question to show), minimum (the smallest number allowed).
    Returns: the number as an int.
    Changes: nothing. Prints a message on a wrong input.
    """
    while True:
        text = input(message)
        try:
            number = int(text)
        except ValueError:
            print("Please enter a whole number, for example 20.")
            continue
        if number >= minimum:
            return number
        print(f"The number is too small. The minimum is {minimum}.")


def binary_check(options_dict, target):
    """
    Finds the smallest key that is >= target, using binary search.
    Gets: options_dict (number keys), target (a number).
    Returns: the value of that key, or None if no key is big enough.
    Changes: nothing.
    """
    values = sorted(options_dict.keys())
    left = 0
    right = len(values) - 1
    best = None

    while left <= right:
        mid = (left + right) // 2
        if values[mid] >= target:
            best = options_dict[values[mid]]
            right = mid - 1
        else:
            left = mid + 1

    return best

def find_max_canvas(pattern, Yarnlim,x ,y , unit_yarn):
    """
    Finds the canvas that uses the most yarn without passing the limit.
    Gets: pattern name, Yarnlim (cm we have), x and y (the most units down
          and across), unit_yarn (cm for one unit, with the needle factor).
    Returns: yarn used in cm, rows, cols.
    Changes: nothing.
    """
    options_dict= {}
    for i in range(1,x+1):
        for j in range(1,y+1):
            cost= i*j*unit_yarn
            leftover= Yarnlim- cost
            newrows = i * len(Patterns[pattern]["grid"]) 
            newcols = j * len(Patterns[pattern]["grid"][0])
            options_dict[leftover]= (cost,newrows, newcols)

    max_yarn, newrows, newcols = binary_check(options_dict, 0)
    return max_yarn, newrows, newcols

def find_best_needle(target_factor, needles_dict):
    """
    Finds the thickest needle we have enough yarn for.
    Gets: target_factor (the biggest yarn factor allowed),
          needles_dict (needle name -> yarn factor).
    Returns: the needle name, or "2.5mm" (the thinnest) if none fits.
    Changes: nothing.
    """
    best = "2.5mm"
    for needle in needles_dict:
        factor = needles_dict[needle]
        if factor <= target_factor and factor > needles_dict[best]:
            best = needle
    return best

def pattern_yarn(pattern):
    """
    Calculates the yarn for one pattern unit, before the needle factor.
    Gets: pattern name.
    Returns: the yarn in cm.
    Changes: nothing.
    """
    grid_yarn = 0
    for row in Patterns[pattern]["grid"]:
        for point in row:
            grid_yarn += Stitch_CM[point]
    return grid_yarn

def how_much_yarn(pattern, base_yarn, Yarnlim, rows, cols, needle):
    """
    Calculates the yarn for the canvas, and shrinks it if there isn't enough.
    Gets: pattern name, base_yarn (cm for one unit before the needle factor),
          Yarnlim (cm we have), rows and cols of the canvas, needle name.
    Returns: yarn used in cm, rows, cols (smaller if the canvas was shrunk).
    Changes: nothing.
    """
    unit_yarn = base_yarn * Needle_Areas[needle]

    x= rows// len(Patterns[pattern]["grid"])
    y= cols// len(Patterns[pattern]["grid"][0])
    yarn_area=x*y*unit_yarn

    if yarn_area>Yarnlim:
        return find_max_canvas(pattern, Yarnlim, x, y, unit_yarn)

    else:
        return yarn_area, rows,cols

def draw_pattern(pattern_name, height, width):
    """
    Builds the drawing by repeating the pattern over the canvas.
    Gets: pattern name, height (rows), width (cols).
    Returns: a list of strings, one for each row.
    Changes: nothing.
    """
    grid = Patterns[pattern_name]["grid"]
    base_height = len(grid)
    base_width = len(grid[0])
    result = []

    for i in range(height):
        row_str = ""
        for j in range(width):
            row_str = row_str + grid[i % base_height][j % base_width]
        result.append(row_str)

    return result
