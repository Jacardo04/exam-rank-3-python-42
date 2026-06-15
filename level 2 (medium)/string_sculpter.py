def string_sculptor(text: str) -> str:
    # initialise result as an empty list
    result = []
    # creat a letter_count and set it to 0
    count = 0
    # create a for loop for characters in text
    for ch in text:
        # check if characters are alphabetical
        if ch.isalpha():
            # check if the letter count is mod 2 == 0
            if count % 2 == 0:
                #  append character in lower to result
                result.append(ch.lower())
            # else append char in upper
            else:
                result.append(ch.upper())
            # increas count
            count += 1
        # if not alphabetical just append to result
        else:
            result.append(ch)

    # return result joined into a string from a list
    return "".join(result)


if __name__ == "__main__":
    print(string_sculptor("HELoLLllo89- 90"))