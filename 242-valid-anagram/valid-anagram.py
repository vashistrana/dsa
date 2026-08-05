class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        v = {}

        # Count characters in s
        for ch in s:
            if ch in v:
                v[ch] += 1
            else:
                v[ch] = 1

        # Remove counts using t
        for ch in t:
            if ch not in v:
                return False

            v[ch] -= 1

            if v[ch] < 0:
                return False

        return True