from main import get_invalid_ids_range, get_invalid_ids_range_at_least_two_consecutive
ids = [
    "11-22",
    "95-115",
    "998-1012",
    "1188511880-1188511890",
    "222220-222224",
    "1698522-1698528",
    "446443-446449",
    "38593856-38593862",
    "565653-565659",
    "824824821-824824827",
    "2121212118-2121212124"

]

invalid_ids = get_invalid_ids_range(ids)
assert sum(invalid_ids) == 1227775554

invalid_ids = get_invalid_ids_range_at_least_two_consecutive(ids)
assert sum(invalid_ids) == 4174379265