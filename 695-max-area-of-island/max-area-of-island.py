class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        row_len = len(grid)
        col_len = len(grid[0])

        max_area = 0

        def dfs(row, col):
            nonlocal max_area
            
            if row < 0 or row >= row_len or col < 0 or col >= col_len or grid[row][col] != 1:
                return 0

            grid[row][col] = 0

            area = 1
            area += dfs(row+1, col)
            area += dfs(row-1, col)
            area += dfs(row, col+1)
            area += dfs(row, col-1)

            max_area = max(max_area, area)

            return area

        for i in range(row_len):
            for j in range(col_len):
                if grid[i][j] == 1:
                    dfs(i, j)


        return max_area
