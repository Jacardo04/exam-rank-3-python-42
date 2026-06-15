def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:
    # copy list1 just incase of the checker
    mergelist = list1.copy()
    # create a for loop for items in the second loop
    for items in list2:
        # append items into the new list
        mergelist.append(items)
    # sort the list with the built in sort fuction
    mergelist.sort()
    # return the list now sorted
    return mergelist




def main():
    list2 = [1, 2, 3]
    list1 = [4, 5, 6]
    list3 = (shadow_merge(list1, list2))
    print(list3)

main()