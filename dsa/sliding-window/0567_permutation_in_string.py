# https://leetcode.com/problems/permutation-in-string/
# Time O(n + m), Space O(1)

from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        m = len(s1)
        need, win = Counter(s1), Counter(s2[:m])
        if win == need:
            return True
        for out, inn in zip(s2, s2[m:]):
            win[inn] += 1
            win[out] -= 1
            if win == need:
                return True
        return False
