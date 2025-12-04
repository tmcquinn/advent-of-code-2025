STARTING_POSITION = 50
MAX_POSITION = 99
MIN_POSITION = 0
input = open("input.txt").read().strip().split("\n")

print (input)
zero_count = 0
current_position = STARTING_POSITION

for instruction in input:
    direction = instruction[0]
    turn = int(instruction[1:])
    position_before = current_position
    if direction == "L":
        # modding by 100, because if we mod by 99 it'll be 0 when the value is 99
        current_position -= (turn % 100)
        zero_count += turn // 100 # need to add the abstracted rotations
    if direction == "R":
        current_position += (turn % 100)
        zero_count += turn // 100 # need to add the abstracted rotations

    print("pos before adjustment: " + str(current_position))
    if current_position < 0:
        # need to add 1 to accomidate for "100"
        if (position_before != 0):
            print("adding to count because position passed 0 under 1")

            zero_count += 1
        current_position = MAX_POSITION + (current_position + 1)
    if current_position > MAX_POSITION:
        # need to subtract 1 to accomidate for "100"
        if (current_position != 100):
            print("adding to count because position passed 0 over 99")

            zero_count += 1
        current_position = (current_position - 1) - MAX_POSITION

    if current_position == 0:
        zero_count += 1
        print("adding to count because position is 0")

    print(current_position)

print("zero count: " + str(zero_count))