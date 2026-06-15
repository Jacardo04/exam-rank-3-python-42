def pattern_tracker(text: str) -> int:
    # create int count
    count = 0
    # create a for loop in range of the lenght of text - 1
    for i in range(len(text) - 1):
        # create an if loop to check if tex[i]and text[i+1] are digits
        if text[i].isdigit() and text[i + 1].isdigit():
            # then create and if int(text[i+1]) == int(text[i] + 1)
            if int(text[i + 1]) == int(text[i]) + 1:
                # then obviously if true ++ the count
                count += 1
    # return count
    return count



if __name__ == "__main__":
    print(pattern_tracker("123a56780123"))