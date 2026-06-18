def hidenp(small: str, big: str) -> bool:
    i = 0
    for ch in big:
        if i < len(small) and ch == small[i]:
            i += 1
    return i == len(small)


if __name__ == "__main__":

    print(hidenp("aec", "abcde"))

