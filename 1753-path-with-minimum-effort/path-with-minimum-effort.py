class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        ROWS, COLS = len(heights), len(heights[0])

        min_heap = [(0, 0, 0)]

        vis = set()

        dirs = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        while min_heap:
            diff, row, col = heapq.heappop(min_heap)

            if (row, col) in vis:
                continue

            vis.add((row, col))

            if (row, col) == (ROWS-1, COLS-1):
                return diff

            for dirR, dirC in dirs:
                newR, newC = row + dirR, col + dirC

                if newR < 0 or newR == ROWS or newC < 0 or newC == COLS or ((newR, newC) in vis):
                    continue

                new_diff = max(diff, abs(heights[newR][newC] - heights[row][col]))

                heapq.heappush(min_heap, (new_diff, newR, newC))
