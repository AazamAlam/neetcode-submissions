class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        rows, cols = len(matrix), len(matrix[0])
        a = 0
        b, c = rows - 1, cols - 1
        res = []
        while len(res) < rows * cols:
            for i in range(a, c + 1):
                print("C1", a, i)
                res.append(matrix[a][i])
            
            for j in range(a + 1, b + 1):
                print("C2", j, b)
                res.append(matrix[j][c])
            if a != b:
                for k in range(c - 1, a - 1, -1):
                    print("C3", b, k)
                    res.append(matrix[b][k])
            
            if a != c:
                for l in range(b - 1, a, -1):
                    print("C4", l, a)
                    res.append(matrix[l][a])
            
            print(a, b, c, res)
            a += 1
            b, c = b-1, c-1
        return res