class Solution(object):
    def reverseSubmatrix(self, grid, x, y, k):
        
        for i in range(k // 2):
            top = x + i
            bottom = x + k - 1 - i

            for j in range(y, y + k):
                grid[top][j], grid[bottom][j] = grid[bottom][j], grid[top][j]

        return grid