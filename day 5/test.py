from main import get_all_fresh_ingredients, get_fresh_ingredients_in_stock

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

number_of_fresh_ingredients = get_all_fresh_ingredients(ranges=ranges)
assert number_of_fresh_ingredients == 14
