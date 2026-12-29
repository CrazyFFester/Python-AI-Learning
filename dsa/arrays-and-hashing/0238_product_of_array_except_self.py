# https://leetcode.com/problems/product-of-array-except-self/
# Time O(n), Space O(1)

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        answer = [1] * n
        suffix = 1

        for i in range(1, n):
            answer[i] = answer[i-1] * nums[i-1]

        for i in range(n-1, -1, -1):
            answer[i] *= suffix
            suffix *= nums[i]

        return answer
