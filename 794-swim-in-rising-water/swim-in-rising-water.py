class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        min_heap = [(grid[0][0], 0, 0)]

        vis = set()

        direction = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        while min_heap:
            ht, row, col = heapq.heappop(min_heap)

            if (row, col) in vis:
                continue

            vis.add((row, col))

            if (row, col) == (ROWS-1, COLS-1):
                return ht

            for dirR, dirC in direction:
                newR, newC = row+dirR, col+dirC

                if newR < 0 or newC < 0 or newR == ROWS or newC == COLS or ((newR, newC) in vis):
                    continue

                new_ht = max(ht, grid[newR][newC])

                heapq.heappush(min_heap, (new_ht, newR, newC))