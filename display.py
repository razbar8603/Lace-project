from dect import Patterns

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
            result.append(row_str)
            
    return result
        
