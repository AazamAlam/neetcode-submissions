class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        mapping = defaultdict(set) #preq, dep
        in_nodes = [0] * numCourses
        
        for curr in prerequisites:
            a, b = curr[0], curr[1]
            mapping[b].add(a) 
            in_nodes[a] += 1

        q = deque()
        for i in range(numCourses):
            if in_nodes[i] == 0:
                q.append(i)
        
        result = []
        while q:
            curr = q.popleft()
            result.append(curr)

            for dep in mapping[curr]:
                in_nodes[dep] -= 1
                if in_nodes[dep] == 0:
                    q.append(dep)
            
        return result if len(result) == numCourses else []
    
    #no need to maintain visited or added (since it doesn't show up in future dependants of curr)