input = open("input.txt").read().strip().split("\n")

# idea -

# add numbers to dictionary list and pair with index, sort to get the highest number. get position of highest.
# get subset of list after highest number. Get subset of list after highest number. sort subset. get highest number
# from that list.append

# if the highest number is at the end, there wont be another number, so i need to accomodate for that by going to 
# the next highest.

# EDGE CASE THAT GOT ME ! If you sort and index at the end, the highest number may not be the first highest to have occured
# so you may miss out on a 88 or 99. To fix this i reversed the sort then indexed form the front

sum = 0
for i in range(0, len(input)):
    battery_dict = list()
    print(input[i])
    for j in range(0, len(input[i])):
        battery_dict.append({'index': j, 'value': input[i][j]})
    
    iter = 0
    found_num = False
    found_number_str = ""
    while not found_num:
        sorted_list =  (sorted(battery_dict, reverse=True, key=lambda battery: battery['value']))
        biggest_number = sorted_list[0 + iter]['value']
        print("BIGGEST FIRST NUM: " + biggest_number)
        biggest_number_index = sorted_list[0 + iter]['index']
        print("BIGGEST NUMBER INDEX " + str(biggest_number_index))
        sorted_sublist_from_biggest = sorted(battery_dict[biggest_number_index + 1:], key=lambda battery: battery['value'])
        
        if (len(sorted_sublist_from_biggest) - 1 < 0):
            print("Next")
            iter += 1

        else:
            biggest_second = sorted_sublist_from_biggest[len(sorted_sublist_from_biggest) - 1]['value']
            print("BIGGEST second NUM: " + sorted_sublist_from_biggest[len(sorted_sublist_from_biggest) - 1]['value'])
            found_number_str = str(biggest_number) + str(biggest_second)
            print("FOUND NUMBER: " + found_number_str)
            sum += int(found_number_str)
            found_num = True
        
print(sum)