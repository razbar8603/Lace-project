from dect import Patterns, Stitch_CM, Needle_Areas


def check_valid_pattern():
    """Asks for a pattern until the name is valid. Returns the name, or 'q' to quit."""
    while True:
        name = input("Enter pattern (diamond / waves / leaves / flowers), or 'q' to quit: ")
        if name == "q" or name in Patterns:
            return name
        print("Unknown pattern. Please choose one from the list.")


def check_number(message, minimum):
    """Asks for a whole number until it is at least minimum. Returns it as an int."""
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
    """Finds the value of the smallest key >= target using binary search."""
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
    options_dict= {}
    for i in range(1,x+1):
        for j in range(1,y+1):
            cost= i*j*unit_yarn
            leftover= Yarnlim- cost
            newrows = i * len(Patterns[pattern]["grid"]) 
            newcols = j * len(Patterns[pattern]["grid"][0])
            options_dict[leftover]= (cost,newrows, newcols)

    max_yarn, newrows, newcols = binary_check(options_dict, 0)
    print(f"The amount of yarn is too big!,the maxinum the you can achive is {max_yarn}, and it is {newrows} rows and {newcols} cols ")
    return max_yarn, newrows, newcols

def find_best_needle(target_factor, needles_dict):
    best = "2.5mm"
    for needle in needles_dict:
        factor = needles_dict[needle]
        if factor <= target_factor and factor > needles_dict[best]:
            best = needle
    return best

def pattern_yarn(pattern):
    grid_yarn = 0
    for row in Patterns[pattern]["grid"]:
        for point in row:
            grid_yarn += Stitch_CM[point]
    return grid_yarn

def how_much_yarn(pattern, base_yarn, Yarnlim, rows, cols, needle):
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
    Draws the lace pattern on a height x width grid using i (rows) and j (cols).
    """
    grid = Patterns[pattern_name]["grid"]
    base_height = len(grid)
    base_width = len(grid[0])

    for i in range(height):
        row_str = ""
        for j in range(width):
            row_str = row_str + grid[i % base_height][j % base_width]
        print(row_str)