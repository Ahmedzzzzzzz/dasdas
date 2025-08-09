def recursive_length(lst):
    if lst == []:
        return 0
    else:
        return 1 + recursive_length(lst[1:])

my_list = [1, 2, 234, 234, 745, 3, 6, 653]
print("Length of array:", recursive_length(my_list))
