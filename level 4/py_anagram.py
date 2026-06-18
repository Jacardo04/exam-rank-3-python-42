def anagram(s1: str, s2: str) -> bool:
    s1 = s1.lower()
    s2 = s2.lower()
    s2 = s2.replace(" ", "")
    s1 = s1.replace(" ", "")

    return sorted(s1) == sorted(s2)