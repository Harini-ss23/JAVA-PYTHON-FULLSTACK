class Solution(object):
    def zigzagTraversal(self, grid):
        
        rows = len(grid)
        cols = len(grid[0])

        result = []
        take = True

        for i in range(rows):
            if i % 2 == 0:
                
                for j in range(cols):
                    if take:
                        result.append(grid[i][j])
                    take = not take
            else:
               
                for j in range(cols - 1, -1, -1):
                    if take:
                        result.append(grid[i][j])
                    take = not take

        return result