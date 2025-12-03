from main import get_n_highest_batteries_in_bank

battery_banks = [
    "987654321111111",
    "811111111111119",
    "234234234234278",
    "818181911112111"
]

# assignment 1
max_joltages = get_n_highest_batteries_in_bank(battery_banks, n=2)
assert max_joltages == [98, 89, 78, 92]
assert sum(max_joltages) == 357

# assignment 2
max_joltages = get_n_highest_batteries_in_bank(battery_banks)
assert max_joltages == [987654321111, 811111111119, 434234234278, 888911112111]
assert sum(max_joltages) == 3121910778619