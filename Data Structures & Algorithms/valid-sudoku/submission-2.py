class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowset = [set() for _ in range(9)]
        colset = [set() for _ in range(9)]
        boxset = [set() for _ in range(9)]

        for i in range(len(board)):
            for j in range(len(board[0])):
                char = board[i][j]
                if char == ".":
                    continue
                if char in rowset[i] or char in colset[j] or char in boxset[i//3 * 3 + j//3]:
                    return False
                else:
                    rowset[i].add(char)
                    colset[j].add(char)
                    boxset[i//3 * 3 + j//3].add(char)
        return True
        