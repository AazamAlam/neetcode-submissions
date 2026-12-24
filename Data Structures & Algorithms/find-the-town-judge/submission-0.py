class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        edges_in = [0] * n
        edges_out = [0] * n

        for i, j in trust:
            edges_in[j - 1] += 1
            edges_out[i - 1] += 1

        for i in range(n):
            if edges_in[i] == n - 1 and edges_out[i] == 0:
                return i + 1

        return -1