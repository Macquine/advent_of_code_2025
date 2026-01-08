with open("input.txt", "r") as input:
    data = input.readlines()
    data = [line.strip().replace("\n", "") for line in data]
    separator_index = data.index("")
    ranges = data[:separator_index]
    ingredients = data[separator_index+1:]
    ingredients = list(map(int, ingredients))
    ranges = [
            range(int(x.split("-")[0]),
                  int(x.split("-")[1])+1
                  ) for x in ranges
        ]


def get_fresh_ingredients_in_stock(ingredients: list[int], ranges: list[range]) -> list[int]:
    """Find all ingredients (numbers) which are present in any range of ingredients (numbers) 

        Args:
            ingredients: a list of ingredients for which to check presence in ranges
            ranges: a list of ranges of ingredients in which to check the occurence of ingredients.

        Returns:
            A list of ingredients which are present in the passed ranges of ingredients. 
    """
    fresh_ingredients = [
        ingredient for ingredient in ingredients if
        any(ingredient in r for r in ranges)
    ]

    return fresh_ingredients


def _find_non_overlapping_ranges(ranges: list[range], start_index=0) -> list[range]:
    """Takes a list of ranges as input and merges all overlapping ranges
    returning a list of ranges where each number in the original list of ranges
    is only in exactly one range.

    The function expects the list of ranges which is being passed to be sorted based on
    range.start. The logic in the function relies on this.

    Args:
        ranges: a list of ranges sorted on range start, allowing ranges to overlap.

    Returns: a list of ranges where all the overlapping ranges have been merged.
    """

    for index in range(start_index, len(ranges)-1):
        current_range = ranges[index]
        next_range = ranges[index+1]
        if next_range.start >= current_range.start and next_range.stop <= current_range.stop: # next range is completely included in this range, remove it
            return _find_non_overlapping_ranges(start_index=index, ranges=ranges[0 : index+1] + ranges[index+2:])
        elif next_range.start > current_range.stop: # next range is completely outside of the current range, no modification needed
            continue
        elif next_range.start <= current_range.stop: # partially overlapping, combine ranges
            new_range = range(ranges[index].start, ranges[index+1].stop)
            return _find_non_overlapping_ranges(start_index=index, ranges=ranges[:index] + [new_range] + ranges[index+2:])

    return ranges


def get_number_of_fresh_ingredients(ranges: list[range]) -> int:
    """For a list of ranges of ingredients,
    find the number of unique ingredients.

    Args:
        ranges: list of ranges of consecutive ingredient IDs.

    Returns: Total number of unique ingredients in ranges. 
    """

    # find the non overlapping ranges
    ranges = sorted(ranges, key=lambda r: r.start)
    non_overlapping_ranges = _find_non_overlapping_ranges(ranges)

    # need to find overlapping ranges first
    total_of_fresh_ingredients = 0
    for rng in non_overlapping_ranges:
        if rng.stop < rng.start:
            raise ValueError("Range stop should be bigger than range start")
        range_size = rng.stop - rng.start
        total_of_fresh_ingredients += range_size

    return total_of_fresh_ingredients


if __name__ == "__main__":
    fresh_ingredients = get_fresh_ingredients_in_stock(ingredients=ingredients,
                                                        ranges=ranges)
    print("number_of_fresh_ingredients = ", len(fresh_ingredients))

    all_fresh_ingredients: int = get_number_of_fresh_ingredients(ranges=ranges)
    print("total number of unique fresh ingredients = ", all_fresh_ingredients)