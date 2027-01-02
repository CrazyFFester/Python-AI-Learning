# https://leetcode.com/problems/car-fleet/
# Time O(n log n), Space O(n)

class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        position_n_car = sorted(zip(position, speed), reverse=True)
        stack = []

        for pos, spd in position_n_car:
            if not stack or (target - pos) / spd > stack[-1]:
                stack.append((target - pos) / spd)

        return len(stack)
