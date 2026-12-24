class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        reqs = defaultdict(set)

        for curr in prerequisites:
            course, preq = curr[0], curr[1]
            reqs[course].add(preq)
            reqs[preq]

        #print(reqs)

        #Kahn algorithm: analyze if any has 0 out nodes, remove from everywhere repeat
        while reqs:
            remove = -1
            for course in reqs:
                if len(reqs[course]) == 0:
                    remove = course
                    break
            
            if remove == -1:
                return False
            
            for course in reqs:
                if remove in reqs[course]:
                    reqs[course].remove(remove)
            
            reqs.pop(remove)

        
        return True