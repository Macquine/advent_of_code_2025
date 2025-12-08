from main import find_accessible_paper_rolls, find_accessible_paper_rolls_iteratively, count_number_of_accessible_paper_rolls

test_grid = [
    ['.', '.', '@', '@', '.', '@', '@', '@', '@', '.'],
    ['@', '@', '@', '.', '@', '.', '@', '.', '@', '@'],
    ['@', '@', '@', '@', '@', '.', '@', '.', '@', '@'],
    ['@', '.', '@', '@', '@', '@', '.', '.', '@', '.'],
    ['@', '@', '.', '@', '@', '@', '@', '.', '@', '@'],
    ['.', '@', '@', '@', '@', '@', '@', '@', '.', '@'],
    ['.', '@', '.', '@', '.', '@', '.', '@', '@', '@'],
    ['@', '.', '@', '@', '@', '.', '@', '@', '@', '@'],
    ['.', '@', '@', '@', '@', '@', '@', '@', '@', '.'],
    ['@', '.', '@', '.', '@', '@', '@', '.', '@', '.']
]

# Part 1
result = find_accessible_paper_rolls(test_grid)

result_grid: list[str] = []
for line in result:
    result_grid.append("".join(line))

assert result_grid == [
    "..xx.xx@x.",
    "x@@.@.@.@@",
    "@@@@@.x.@@",
    "@.@@@@..@.",
    "x@.@@@@.@x",
    ".@@@@@@@.@",
    ".@.@.@.@@@",
    "x.@@@.@@@@",
    ".@@@@@@@@.",
    "x.x.@@@.x."
]

assert count_number_of_accessible_paper_rolls(result_grid) == 13

# Part 2
result = find_accessible_paper_rolls_iteratively(test_grid)
count= result["count"]
grid = result["grid"]
assert count == 43