class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        #use queue to set it up instead of scanning multiple times for sparse 0s
        courses = defaultdict(set) #preq, dep instead of course, req
        in_nodes = [0] * numCourses

        for curr in prerequisites:
            course, preq = curr[0], curr[1]
            courses[preq].add(course)
            in_nodes[course] += 1

        q = deque()
        for i in range(numCourses):
            if in_nodes[i] == 0:
                q.append(i)
        
        finished = 0
        while q:
            curr = q.popleft()

            #affected dependents
            for dep in courses[curr]:
                in_nodes[dep] -= 1
                if in_nodes[dep] == 0:
                    q.append(dep)
            finished += 1
        
        return finished == numCourses
