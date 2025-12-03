with open("input.txt") as f:
    rotations = f.readlines()
    rotations = [line.replace("\n", "") for line in rotations]

######  exercise 1
def count_dial_lands_on_0() -> int:

    dial_pointer = 50
    number_of_times_hit_0 = 0

    for rotation in rotations:
        rotation_side, rotation_amount = rotation[0], int(rotation[1::])
        if rotation_side == "L":
            rotation_amount *= -1

        dial_pointer = (dial_pointer + rotation_amount) % 100
        if dial_pointer == 0:
            number_of_times_hit_0 += 1

    return number_of_times_hit_0


######  exercise 2
def count_dial_hits_0() -> int:

    dial_pointer = 50
    hits = 0

    for rotation in rotations:
        rotation_side, rotation_amount = rotation[0], int(rotation[1::])
        if rotation_side == "L": 
            if dial_pointer == 0: # if already on 0, exactly rotation amounts divided by 100 floored is hits
                hits += rotation_amount // 100
            elif rotation_amount < dial_pointer:
                hits += 0  # if the roation is less than the pointer we wont hit 0
            else: 
                # we have to add 1 to count the first rotation till 0 to the left
                hits += 1 + (rotation_amount - dial_pointer) // 100
            dial_pointer = (dial_pointer - rotation_amount) % 100
        elif rotation_side == "R":
            hits += (dial_pointer + rotation_amount) // 100  
            dial_pointer = (dial_pointer + rotation_amount) % 100

    return hits

print(count_dial_lands_on_0())
print(count_dial_hits_0())