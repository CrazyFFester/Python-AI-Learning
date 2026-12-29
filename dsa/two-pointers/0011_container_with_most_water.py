# https://leetcode.com/problems/container-with-most-water/
# Time O(n), Space O(1)

class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        l = 0
        r = n - 1
        best = 0

        while l < r:
            width = r - l
            water = min(height[l], height[r]) * width

            best = max(best, water)

            if height[l] < height[r]:
                l += 1
            else:
                r -= 1

        return best
