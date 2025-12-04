input = open("input.txt").read().strip().split(",")


sum = 0

for ranges in input:
    split_range = ranges.split("-")
    start = int(split_range[0])
    end = int(split_range[1])

    for i in range(start, end + 1):
       # print("ID: " + str(i))
        ### mid point is still fine, i need to split it up for each 
        # number under the midpoint, and then compare the rest of the indicies
        # and so if we have 565656
        # i need to check 5, to see if its repeated. its not so i can exit
        # next i need to check 56. if 56 repeats, to the end then i add it
        ###
        str_num = str(i)
        midpoint = len(str_num)//2
        first_half = str_num[0:midpoint]
        end_half = str_num[midpoint:]

        for j in range (0, midpoint):
            comparator = str_num[0:j + 1] 
            all_parts_match = True
            for k in range (0, len(str_num), j + 1):
                if str_num[k:k+j+1] != comparator:
                    all_parts_match = False


            if all_parts_match:
                print ("MATCHING NUMBER: " + str(i))
                sum += i
                break
        

print(sum)