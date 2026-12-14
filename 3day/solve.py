# take input file. read, parse into a dict that maps coordinates (x,y) to a value (# or .) and we can filter out for #
PATH = "input.txt"

def read_file_lines(path):
    with open(path, "r", encoding='utf-8') as file:
        # each line is a row
        lines = []
        for line in file:
            lines.append(line.strip())
    return lines


def parse_grid(grid, ignore_char = ""):
    parsed_grid = {}
    ignore = set(ignore_char)
    for row_num, line in enumerate(grid):
        for col, c in enumerate(line): # actual char c, "# or ."
            if c in ignore:
                continue
            
            parsed_grid[row_num, col] = c
        
    return parsed_grid
            

def part1(path):
    grid_lines = read_file_lines(PATH)
    forest = parse_grid(grid_lines, ignore_char='.')
    
    total_squares = 0
    forest_size = len(grid_lines)
    
    for row, col in forest:
            # check every possible square size that fits in the forest
            for size in range(1, forest_size):
                if (
                    # bottom left
                    (row + size, col) not in forest
                    # top right
                    or (row, col + size) not in forest
                    # bottom right
                    or (row + size, col + size) not in forest
                ):
                    continue

                # if we didn't bail, it's a square!
                total_squares += 1


    return print(total_squares)

def part2(path):
    grid_lines = read_file_lines(PATH)
    forest = parse_grid(grid_lines, ignore_char='.')
    
    total_squares = 0
    forest_size = len(grid_lines)
    
    # in a square formation of trees, it looks like if you rotate a square, each corner(tree) is moving in a clockwise formation. if you rotate other way its counter  clockwise
    # rightmost tree only moves down, bottom right only moves left, bottomleft only moves up
    """
    $...#
    .....
    .....
    .....
    #...#

    .$...
    ....#
    .....
    #....
    ...#.

    ..$..
    .....
    #...#
    .....
    ..#..

    ...$.
    #....
    .....
    ....#
    .#...

    #...$
    .....
    .....
    .....
    #...#
    """
    for row, col in forest:
                # check every possible square size that fits in the forest
                for size in range(1, forest_size): # this loop checks for normal squares, 4 corners no rotations
                    if ( 
                        # bottom left
                        (row + size, col) in forest
                        # top right
                        and (row, col + size) in forest
                        # bottom right
                        and (row + size, col + size) in forest
                    ):
                        total_squares += 1
                    
                    for offset in range(1, size):
                        if (
                        # bottom left
                        (row + size - offset, col - offset) in forest
                        and
                        # top right 
                        (row + offset, col + size - offset) in forest    
                        and 
                        # bottom right
                        (row + size, col + (size - offset * 2)) in forest # it moves along same axis as the anchor (top left)
                        ):
                            total_squares += 1
                            
    return print(total_squares)
if __name__ == "__main__":
    part2(PATH)