class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()

        l = 0
        r = len(people) - 1
        boats = 0

        for u in range(limit, -1, -1):
            l = 0
            r = len(people) - 1
            while l < r:
                print(r)
                curr = people[l] + people[r]

                if curr == u:
                    people = people[:l] + people[l+1:r] + people[r + 1: ]
                    boats += 1
                    r -= 2
                
                elif curr < u:
                    l += 1
                
                else:
                    r -= 1
        
        boats += len(people)
        return boats
