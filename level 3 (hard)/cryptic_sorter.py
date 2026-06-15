def cryptic_sorter(strings: list[str]) -> list[str]:
    def count_vowels(word):
        return sum(1 for ch in word if ch in "aeiouAEIOU")
    return sorted(strings, key=lambda s: (len(s), s.lower(), count_vowels(s)))

if __name__ == "__main__":
    print(cryptic_sorter(["hello", "world", "hi", "test"]))