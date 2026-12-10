class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        n = numCourses
        graph = [[] for _ in range(n)]
        indegree = [0 for _ in range(n)]

        for toTake, firstTake in prerequisites:
            graph[firstTake].append(toTake)
            indegree[toTake]+=1


        queue = deque()

        for i in range(n):
            if indegree[i] == 0:
                queue.append(i)

        result = []

        while queue:
            curr = queue.popleft()
            result.append(curr)

            for neighour in graph[curr]:
                indegree[neighour]-=1
                if indegree[neighour]==0:
                    queue.append(neighour)
                

        if len(result) == n:
            return result

        return []