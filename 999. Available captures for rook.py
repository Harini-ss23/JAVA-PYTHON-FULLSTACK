class Solution(object):
    def numRookCaptures(self, board):
        
        for i in range(8):
            for j in range(8):
                if board[i][j] == 'R':
                    row, col = i, j

        ans = 0

        
        for i in range(row - 1, -1, -1):
            if board[i][col] == 'B':
                break
            if board[i][col] == 'p':
                ans += 1
                break 

        for i in range(row + 1, 8):
            if board[i][col] == 'B':
                break
            if board[i][col] == 'p':
                ans += 1
                break

        for j in range(col - 1, -1, -1):
            if board[row][j] == 'B':
                break
            if board[row][j] == 'p':
                ans += 1
                break

        for j in range(col + 1, 8):
            if board[row][j] == 'B':
                break
            if board[row][j] == 'p':
                ans += 1
                break

        return ans