# https://leetcode.com/problems/valid-sudoku/
# Time O(1), Space O(1)

class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = {(i, j): set() for i in range(3) for j in range(3)}

        for r, row in enumerate(board):
            for c, digit in enumerate(row):
                if digit == ".":
                    continue
                box = (r // 3, c // 3)
                if digit in rows[r] or digit in cols[c] or digit in boxes[box]:
                    return False

                rows[r].add(digit)
                cols[c].add(digit)
                boxes[box].add(digit)

        return True
