def twist_sequence(arr: list[int], k: int) -> list[int]:
    # check if k is less than 0
    if k < 0:
        return arr
    # check if array is less than 0
    if len(arr) == 0:
        return arr
    # pop the stack by K
    for i in range(k % len(arr)):
        temp = arr.pop()
        arr.insert(0, temp)
    # insert poped ints back
    return arr
    # return array




if __name__ == "__main__":
    print(twist_sequence([1, 2, 3, 4, 5], 4))
