from collections import deque, defaultdict

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        result: list[int] = []
        adj_list: dict[int, list[int]] = defaultdict(list)
        indegree: dict[int, int] = {}
        for i in range(numCourses):
            indegree[i] = 0

        for req in prerequisites:
            adj_list[req[1]].append(req[0])
            indegree[req[0]] += 1
        
        q: deque = deque()
        for k, v in indegree.items():
            if v == 0:
                q.append(k)
        
        while q:
            cur: int = q.popleft()
            result.append(cur)
            for course in adj_list[cur]:
                indegree[course] -= 1
                if indegree[course] == 0:
                    q.append(course)
        
        return result if len(result) == numCourses else []
        