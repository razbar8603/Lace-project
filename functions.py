from dect import Patterns, Needles

def check_rows_and_cols(height, width, pattern, max_height, max_width):
    rows = Patterns[pattern]["rows"]
    cols = Patterns[pattern]["cols"]
    max_area = max_height * max_width

    if height < rows:
        r_rows = rows
    else:
        r_rows = (height // rows) * rows

    if width < cols:
        r_cols = cols
    else:
        r_cols = (width // cols) * cols

    r_area = r_rows * r_cols
    if r_area > max_area:
        if max_height < rows or max_width < cols:
            return None
        r_rows = (max_height // rows) * rows
        r_cols = (max_width // cols) * cols

    return (r_rows, r_cols)

def find_best_needle(target_area, needles_dict):
    areas = sorted(needles_dict.keys())
    left = 0
    right = len(areas) - 1
    best = ""

    while left <= right:
        mid = (left + right) // 2
        if areas[mid] >= target_area:
            best = needles_dict[areas[mid]]
            right = mid - 1
        else:
            left = mid + 1

    return best