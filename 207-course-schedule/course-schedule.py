class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        n = numCourses
        graph = [[]*n for _ in range(n)]
        for toTake, firstTake in prerequisites:
            graph[firstTake].append(toTake)

        def checkCycle(vertex):
            queue = deque([vertex])
            visited = set([vertex])

            while queue:
                curr = queue.popleft()

                for neighour in graph[curr]:
                    if neighour == vertex:
                        return True

                    if neighour not in visited:
                        queue.append(neighour)
                        visited.add(neighour)

            return False

        for i in range(n):
            if checkCycle(i):
                return False

        return True