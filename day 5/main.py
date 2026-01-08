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


def get_fresh_ingredients_in_stock(ingredients, ranges) -> list[int]:
    fresh_ingredients = [
        ingredient for ingredient in ingredients if
        any(ingredient in r for r in ranges)
    ]

    return fresh_ingredients


def find_non_overlapping_ranges(ranges) -> list[range]:

    # TODO: when we have completeled an index completely we do not have to go over it again

    for index, current_range in enumerate(ranges[0:-1]):
        next_range = ranges[index+1]
        if next_range.start > current_range.start and next_range.stop < current_range.stop: # next range is completely included in this range, remove it
            return find_non_overlapping_ranges(ranges[0 : index+1] + ranges[index+2:])
        elif next_range.start > current_range.stop: # next range is completely outside of the current range, no modification needed
            continue
        elif next_range.start <= current_range.stop: # partially overlapping, combine ranges
            new_range = range(ranges[index].start, ranges[index+1].stop)
            return find_non_overlapping_ranges(ranges[:index] + [new_range] + ranges[index+2:])

    return ranges


def get_number_of_fresh_ingredients(ranges: list[range]) -> int:
    # find the non overlapping ranges
    ranges = sorted(ranges, key=lambda r: r.start)
    non_overlapping_ranges = find_non_overlapping_ranges(ranges)

    # need to find overlapping ranges first
    total_of_fresh_ingredients = 0
    for rng in non_overlapping_ranges:
        if rng.stop < rng.start:
            raise ValueError("Range stop should be bigger than range start")
        range_size = rng.stop - rng.start
        total_of_fresh_ingredients += range_size

    return total_of_fresh_ingredients

if __name__ == "__main__":
    # fresh_ingredients = get_fresh_ingredients_in_stock(ingredients=ingredients,
    #                                                     ranges=ranges)
    # print(fresh_ingredients)
    # print("number_of_fresh_ingredients = ", len(fresh_ingredients))
    all_fresh_ingredients: int = get_number_of_fresh_ingredients(ranges=ranges)
    print(all_fresh_ingredients) # 330585940198605 -> too low
    # probably there is something wrong with the non overlapping ranges logic.
    # need to check what happens at the end of the iterations
    # do we properly take into account beginning and end of ranges to overlap?

