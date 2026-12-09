class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        row_len = len(grid)
        col_len = len(grid[0])

        def dfs(row, col):
            if row < 0 or row >= row_len or col < 0 or col >= col_len or grid[row][col] != '1':
                return

            grid[row][col] = '0'
            dfs(row+1, col)
            dfs(row-1, col)
            dfs(row, col+1)
            dfs(row, col-1)

        noOfCol = 0
        for i in range(row_len):
            for j in range(col_len):
                if grid[i][j] == '1':
                    dfs(i, j)
                    noOfCol+=1

        return noOfCol