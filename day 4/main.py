from copy import deepcopy

with open("input.txt") as f:
    grid = f.readlines()
    grid = [list(line.replace("\n", "")) for line in grid]

# for the puzzle, there is two options: either when we remove a paper roll some other paper rolls may become accessible 
# and we have to take this into account, or we only look at the original grid 

def find_accessible_paper_rolls(grid: list[list[str]]) -> list[list[str]]:
    # TODO: before I was able to get the answer of part 2 with doing in place changes on the array, then I changed something and now it is not possible anymore using in place changes.

    grid_copy = deepcopy(grid)

    for row_index, row in enumerate(grid):
        for column_index, value in enumerate(row):
            adjacent_positions = []
            if (column_index - 1) >= 0 and (row_index - 1) >= 0:
                top_left = grid[row_index-1][column_index-1]
                adjacent_positions.append(top_left)
            if (row_index - 1) >= 0:
                above = grid[row_index-1][column_index]
                adjacent_positions.append(above)
            if (row_index - 1) >= 0 and (column_index + 1) <= (len(grid[0]) - 1):
                top_right = grid[row_index-1][column_index+1]
                adjacent_positions.append(top_right)
            if (column_index - 1) >= 0:
                to_the_left = grid[row_index][column_index-1]
                adjacent_positions.append(to_the_left)
            if (column_index + 1) <= (len(grid[0]) - 1):
                to_the_right = grid[row_index][column_index+1]
                adjacent_positions.append(to_the_right)
            if (row_index + 1) <= len(grid) - 1 and (column_index - 1 >= 0):
                below_left = grid[row_index+1][column_index-1]
                adjacent_positions.append(below_left)
            if (row_index+1) <= len(grid) - 1:
                below = grid[row_index+1][column_index]
                adjacent_positions.append(below)
            if  (
                    (row_index+1) <= len(grid) - 1 and
                    column_index + 1 <= (len(grid[0]) - 1)
                ):
                below_right = grid[row_index+1][column_index+1]
                adjacent_positions.append(below_right)

            filter_paper_rolls = lambda x: True if x == "@" else False
            filterered = list(filter(filter_paper_rolls, adjacent_positions))
            number_of_adjacent_rolls: int = len(filterered)
            if number_of_adjacent_rolls < 4 and grid[row_index][column_index] == "@":
                grid_copy[row_index][column_index] = "x"

    # TODO: count the number of rolls which can be removed already internally so no second function is needed.
    return grid_copy


def count_number_of_accessible_paper_rolls(grid):
    result_grid = []
    for line in grid:
        result_grid.append("".join(line))
    accessible_count = "".join(result_grid).count("x")
    return accessible_count


def find_accessible_paper_rolls_iteratively(grid):
    previous_count = 0
    while True:
        grid = find_accessible_paper_rolls(grid)
        count = count_number_of_accessible_paper_rolls(grid)
        if count == previous_count:
            break
        previous_count = count

    return {"grid": grid, "count": count}


if __name__ == "__main__":
    # Part 1:
    result_grid=find_accessible_paper_rolls(grid)
    count = count_number_of_accessible_paper_rolls(result_grid)
    print(count)

    # part 2:
    all_accessible_count = find_accessible_paper_rolls_iteratively(grid)["count"]
    print(all_accessible_count)