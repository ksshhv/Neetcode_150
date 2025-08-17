class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        for i in range(9):
            row = [0]*9
            for j in range(9):
                if board[i][j] != "." :
                    if row[int(board[i][j])-1] != 0:
                        return False
                    else :
                        row[int(board[i][j])-1] = 1
        
        for j in range(9):
            col = [0]*9
            for i in range(9):
                if board[i][j] != "." :
                    if col[int(board[i][j])-1] != 0:
                        return False
                    else :
                        col[int(board[i][j])-1] = 1
                        
        sqrs = [[0] * 9 for _ in range(9)]
        for i in range(9):
            for j in range(9):
                k = (i//3)*3+(j//3)
                if board[i][j] != "." :
                    if sqrs[k][int(board[i][j])-1] != 0:
                        return False
                    else :
                        sqrs[k][int(board[i][j])-1] = 1

        return True