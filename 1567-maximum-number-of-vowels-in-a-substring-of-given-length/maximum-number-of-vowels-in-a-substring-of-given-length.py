class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        n = len(s)
        if n < k:
            return 0

        vowels = {'a', 'e', 'i', 'o', 'u'}
        count = 0

        for ch in s[:k]:
            if ch in vowels:
                count += 1

        max_vowels = count
        low = 0

        for high in range(k, n):
            if s[high] in vowels:
                count += 1
            if s[low] in vowels:
                count -= 1
            low += 1
            max_vowels = max(max_vowels, count)

        return max_vowels