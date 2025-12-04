input = open("example.txt").read().strip().split(",")


sum = 0

for ranges in input:
    split_range = ranges.split("-")
    start = int(split_range[0])
    end = int(split_range[1])

    for i in range(start, end + 1):
        str_num = str(i)
        midpoint = len(str_num)//2
        first_half = str_num[0:midpoint]
        end_half = str_num[midpoint:]
        print("first half: " + first_half + " end half: " + end_half)
        if (first_half == end_half):
            print("MATCH adding " + str(i))
            sum += i
        

print(sum)