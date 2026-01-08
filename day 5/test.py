from main import (get_number_of_fresh_ingredients,
                  get_fresh_ingredients_in_stock,
                  _find_non_overlapping_ranges
                  )

ingredients = [
    1,
    5,
    8,
    11,
    17,
    32
]
ranges = [
    range(3, 6),
    range(10, 15),
    range(16, 21),
    range(12, 19)
]

fresh_in_stock = get_fresh_ingredients_in_stock(ingredients=ingredients,
                                                            ranges=ranges)
assert len(fresh_in_stock) == 3

number_of_fresh_ingredients = get_number_of_fresh_ingredients(ranges=ranges)
assert number_of_fresh_ingredients == 14

ranges = [
    range(3, 6),
    range(10, 15),
    range(16, 21),
    range(12, 19)
]
ranges = sorted(ranges, key=lambda r: r.start)
non_overlapping = _find_non_overlapping_ranges(ranges)
assert non_overlapping == [
    range(3, 6),
    range(10, 21)
]

ranges = [
    range(1, 20),
    range(2, 20),
    range(3, 20)
]
non_overlapping = _find_non_overlapping_ranges(ranges)
assert non_overlapping == [
    range(1, 20)
]

ranges = [
    range(1, 5),
    range(5, 10),
    range(10, 15)
]
non_overlapping = _find_non_overlapping_ranges(ranges)
assert non_overlapping == [
    range(1, 15)
]

ranges = [
    range(1,5),
    range(6, 10),
    range(11, 15)
]
non_overlapping = _find_non_overlapping_ranges(ranges)
assert non_overlapping == [
    range(1,5),
    range(6, 10),
    range(11, 15)
]

ranges = [
    range(12693815481656, 17468032426995),
    range(12693815481656, 12693815481657)
] 
ranges = sorted(ranges, key=lambda r: r.start)
non_overlapping = _find_non_overlapping_ranges(ranges)
assert non_overlapping == [
    range(12693815481656, 17468032426995),
]

ranges = [
    range(12693815481656, 12693815481657),
    range(12693815481656, 17468032426995)
] 
non_overlapping = _find_non_overlapping_ranges(ranges)
assert non_overlapping == [
    range(12693815481656, 17468032426995)
]