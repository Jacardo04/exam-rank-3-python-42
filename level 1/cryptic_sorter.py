def cryptic_sorter(strings: list[str]) -> list[str]:
    # Create a helper function to count vowels in a word
    return sorted(strings,key=lambda s:(len(s), s.lower()))
if __name__ == "__main__":
    print(cryptic_sorter(["hello", "world", "hi", "test"]))
