def get_invalid_ids_range(id_ranges: list[str]) -> list[int]:

    invalid_ids = []

    for id_range in id_ranges:
        first_id, last_id = id_range.split("-")
        if first_id.startswith("0") or last_id.startswith("0"):
            continue
        for i in range(int(first_id), int(last_id)+1):
            length_of_number = len(str(i))
            number_as_string = str(i)
            if length_of_number % 2 == 0:
                first_half = number_as_string[:int(length_of_number/2)]
                second_half = number_as_string[int(length_of_number/2):]
                if first_half == second_half:
                    invalid_ids.append(int(first_half+second_half))

    return invalid_ids


def get_invalid_ids_range_at_least_two_consecutive(id_ranges: list[str]) -> list[int]:

    invalid_ids = []

    for id_range in id_ranges:
        first_id, last_id = id_range.split("-")
        if first_id.startswith("0") or last_id.startswith("0"):
            continue
        for i in range(int(first_id), int(last_id)+1):
            found_invalid_id = False
            length_of_number = len(str(i))
            number_as_string = str(i)
            for substring_length in range(1, (length_of_number//2)+1):
                if found_invalid_id is True:
                    continue
                if length_of_number % substring_length != 0:
                    continue
                search_substring = number_as_string[0:substring_length]
                remainder_of_string = number_as_string[substring_length:]
                mask_begin = 0
                mask_end = substring_length
                invalid_id = search_substring
                while mask_end <= len(remainder_of_string):
                    remainder_substring = remainder_of_string[mask_begin:mask_end]
                    if remainder_substring == search_substring:
                        invalid_id+=remainder_substring
                        mask_begin+=substring_length
                        mask_end+=substring_length
                        if mask_end == length_of_number:
                            found_invalid_id = True
                            invalid_ids.append(int(invalid_id))
                    else:
                        break

    return invalid_ids


if __name__ == "__main__":
    with open("input.txt") as f:
        ids = f.read().split(",")

        # challenge 1:
        invalid_ids = get_invalid_ids_range(ids)
        print(sum(invalid_ids))

        # challenge 2:
        invalid_ids = sum(get_invalid_ids_range_at_least_two_consecutive(ids))
        print(invalid_ids)
