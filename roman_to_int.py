# roman_to_int.py
def roman_to_int(s: str) -> int:
    """Convert a Roman numeral to an integer. Raises ValueError on invalid input."""
    if not s or not isinstance(s, str):
        raise ValueError("Input must be a non-empty string")

    s = s.upper()
    vals = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    for ch in s:
        if ch not in vals:
            raise ValueError(f"Invalid Roman numeral character: {ch}")

    total = 0
    n = len(s)
    for i, ch in enumerate(s):
        v = vals[ch]
        if i + 1 < n and v < vals[s[i + 1]]:
            total -= v
        else:
            total += v
    return total


if __name__ == "__main__":
    import sys
    if len(sys.argv) == 2:
        try:
            print(roman_to_int(sys.argv[1]))
        except ValueError as e:
            print("Error:", e)
            sys.exit(1)
    else:
        # Quick self-test
        tests = {
            "III": 3, "IV": 4, "IX": 9, "LVIII": 58,
            "MCMXCIV": 1994, "MMXXV": 2025, "CDXLIV": 444
        }
        failed = False
        for rn, expected in tests.items():
            got = roman_to_int(rn)
            if got != expected:
                print(f"FAIL: {rn} -> got {got}, expected {expected}")
                failed = True
        if not failed:
            print("All quick tests passed.")cd