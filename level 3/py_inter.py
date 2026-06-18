def inter(s1: str, s2: str) -> str:
    result = []
    seen = set()

    for ch in s1:
        if ch in s2 and ch not in seen:
            result.append(ch)
            seen.add(ch)
    return "".join(result)