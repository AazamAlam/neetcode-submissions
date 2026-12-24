class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        res = [[1]]
        for row in range(1, numRows):
            curr = []

            for i in range(len(res[-1]) - 1):
                curr.append(res[-1][i] + res[-1][i+1])
            print(curr)
            curr = [1] + curr + [1]
            res.append(curr)
        
        return res
                
