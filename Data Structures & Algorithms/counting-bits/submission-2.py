class Solution:
    def countBits(self, n: int) -> List[int]:
        
        res = [0] * (n+1)

        curr = 1
        for i in range(1, n+1):
            if i == curr * 2:
                curr = i
            res[i] = 1 + res[i - curr]
        return res