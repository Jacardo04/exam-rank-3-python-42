def cryptic_sorter(strings: list[str]) -> list[str]:

    # Create a helper function to count vowels in a word
    def count_vowels(word):

        # Count every character that is a vowel and return the total
        return sum(1 for ch in word if ch in "aeiouAEIOU")

    # Sort the strings using multiple sorting rules
    # The list to sort
    # Create a sort key for each string
    # Primary sort:
    # Sort by string length (shortest first)
	# Secondary sort:
    # Sort alphabetically ignoring case
    # Tertiary sort:
    # Sort by number of vowels (ascending)
    return sorted(strings,key=lambda s: (len(s), s.lower(),count_vowels(s)))

if __name__ == "__main__":
    print(cryptic_sorter(["hello", "world", "hi", "test"]))