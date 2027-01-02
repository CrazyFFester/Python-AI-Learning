# https://leetcode.com/problems/evaluate-reverse-polish-notation/
# Time O(n), Space O(n)

class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        for x in tokens:
            if x in ("+", "-", "*", "/"):
                match x:
                    case "+":
                        new = stack.pop() + stack.pop()
                        stack.append(new)
                    case "-":
                        x = stack.pop()
                        new = stack.pop() - x
                        stack.append(new)
                    case "*":
                        new = stack.pop() * stack.pop()
                        stack.append(new)
                    case "/":
                        x = stack.pop()
                        new = int(stack.pop() / x)
                        stack.append(new)
            else:
               stack.append(int(x))

        return stack[0]
