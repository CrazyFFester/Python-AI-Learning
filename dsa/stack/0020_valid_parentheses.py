# https://leetcode.com/problems/valid-parentheses/
# Time O(n), Space O(n)

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        parentheses = {")": "(", "]": "[", "}": "{"}

        for x in s:
            if x in parentheses:
                if stack and stack[-1] == parentheses[x]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(x)

        return True if not stack else False
