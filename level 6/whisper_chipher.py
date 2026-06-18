def whisper_cipher(text: str, shift: int) -> str:
    # set strings lower and upper and an empty string result
    upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    lower = "abcdefghijklmnopqrstuvwxyz"
    result = ""
    # create a for loop for chars in text
    for char in text:
        #check if char is lower
        if char in lower:
            # set index to lower.index(char)
            index = lower.index(char)
            # creat a new index by adding index and shift then mod by 26(duh alphabet)
            new_index = (index + shift) % 26
            # result += to lower of the new index
            result += lower[new_index]

        # repeat all above but for uppercase
        elif char in upper:
            index = upper.index(char)
            new_index = (index + shift) % 26
            result += upper[new_index]

        # if its not in the strings just add the char to result
        else:
            result += char


    # return result
    return result



if __name__ == "__main__":
    print(whisper_cipher("hello", 3))
