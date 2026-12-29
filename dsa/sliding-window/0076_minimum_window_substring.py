# https://leetcode.com/problems/minimum-window-substring/
# Time O(52·n)

from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need, window = Counter(t), Counter()
        best_len, best_l = len(s) + 1, 0
        l = 0
        for r, ch in enumerate(s):
            window[ch] += 1
            while window >= need:
                if r - l + 1 < best_len:
                    best_len, best_l = r - l + 1, l
                window[s[l]] -= 1
                l += 1
        return s[best_l:best_l + best_len] if best_len <= len(s) else ""
