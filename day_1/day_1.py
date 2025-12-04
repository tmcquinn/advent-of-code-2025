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
    if direction == "L":
        # modding by 100, because if we mod by 99 it'll be 0 when the value is 99
        current_position -= (turn % 100)
    if direction == "R":
        current_position += (turn % 100)

    if current_position < 0:
        # need to add 1 to accomidate for "100"
        current_position = MAX_POSITION + (current_position + 1)

    if current_position > MAX_POSITION:
        # need to subtract 1 to accomidate for "100"
        current_position = (current_position - 1) - MAX_POSITION
    
    if current_position == 0:
        zero_count += 1

    print(current_position)

print("zero count: " + str(zero_count))