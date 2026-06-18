def echo_validator(text: str) -> bool:
    # first remove leading white spaces and tailing with strip
    text = text.strip()
    # create tlist and split all the words text(" ")
    word = text.split(" ")
    # creat new word by "".join(tlist) this will join all characters
    nw = "".join(word)
    # reverse the word using [::-1]
    rev = nw[::-1]

    # then make sure if the newword and the rversed word are == if yes
    if nw.lower() == rev.lower():
        return True
    else: 
        return False
    # return true else false
  


if __name__ == "__main__":
    print(echo_validator("A man a plan a canal Panama"))
