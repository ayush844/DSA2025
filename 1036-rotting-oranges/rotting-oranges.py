class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        noOfFresh = 0
        time = 0

        q = deque()

        def rotFruit(i, j):
            nonlocal noOfFresh

            if i < 0 or i >= ROWS or j < 0 or j >= COLS or grid[i][j] != 1:
                return

            grid[i][j] = 2
            noOfFresh-=1
            q.append((i, j))

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    noOfFresh+=1
                elif grid[i][j] == 2:
                    q.append((i, j))

        while q and noOfFresh > 0:
            for _ in range(len(q)):
                i, j = q.popleft()

                rotFruit(i+1, j)
                rotFruit(i-1, j)
                rotFruit(i, j+1)
                rotFruit(i, j-1)

            time+=1

        return time if noOfFresh==0 else -1