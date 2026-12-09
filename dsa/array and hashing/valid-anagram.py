# Input: s = "anagram", t = "nagaram"
# Output: true

def isAnagram(s: str, t:str) -> bool:
    if len(s) != len(t):
        return False

    counts : dict[str, int] = {}
    for char_s , char_t in zip(s,t):
        counts[char_s] = counts.get(char_s, 0) + 1
        counts[char_t] = counts.get(char_t, 0) - 1
    return all(count == 0 for count in counts.values())

print(isAnagram("anagram", "nagrama"))


'''1. Quick length check: If s.length !== t.length, immediately return false.
2. Count characters: Loop through both strings simultaneously—increment the count for s[i] and decrement the count for t[i].
3. Verify zero counts: If every character count ends at 0, the strings are anagrams (true); otherwise, return false.'''