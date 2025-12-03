with open("input.txt") as f:
    battery_banks = f.readlines()
    battery_banks = [bank.replace("/n", "").strip() for bank in battery_banks if bank != "\n"]


def get_n_highest_batteries_in_bank(
            battery_banks: list[str], n=12
        ) -> list[int]:
    """For a list of numbers represented as strings, for each number string
        Find the highest number which can be composed using only n numbers.

    Constraint: after a number has been chosen, all the numbers before the
      number may not be chosen anymore.

        Args:
            n: the length the resulting number should be long
            battery_banks: a list of strings for which the highest
                composable number should be found.

        Returns: a list of integers
    """

    highest_batteries = []

    for bank in battery_banks:
        bank_max_joltage = ""
        bank_from_index = 0
        for i in range(-n+1, 1, 1):
            if i == 0:
                i = None    # to make sure we index the bank until the end as [:0] does index an empty list
            search_bank = bank[bank_from_index:i]
            highest_joltage = max(search_bank)
            highest_joltage_index = bank.find(highest_joltage, bank_from_index)
            bank_from_index = highest_joltage_index+1
            bank_max_joltage += highest_joltage
        highest_batteries.append(int(bank_max_joltage))

    return highest_batteries


if __name__ == "__main__":
    # Part One
    highest_joltages = get_n_highest_batteries_in_bank(battery_banks, n=2)   
    total_joltages = sum(highest_joltages)
    print(total_joltages)

    # Part Two
    highest_joltages = get_n_highest_batteries_in_bank(battery_banks)
    total_joltages = sum(highest_joltages)
    print(total_joltages)