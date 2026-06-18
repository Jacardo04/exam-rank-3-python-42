
def bracket_validator(s: str) -> bool:
    # create and empty stack
    stack = []
    # create a dictionary with the pairs
    pair = { "[": "]", "(": ")", "{": "}"}
    # create a for loop for the characters in s
    for char in s:
        # check if the character is in pair
        if char in pair:
            # if yes append to stack
            stack.append(char)
            # else if char not in pair.values
        elif char not in pair.values():
            # continue the loop
            continue
        # else if its not in the stack or the pair[stack.pop()] != the char
        elif not stack or pair[stack.pop()] != char:
            # return false
            return False
        # return the len(stack) == 0
    return len(stack) == 0