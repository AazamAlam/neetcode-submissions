class Solution:
    def reverse(self, x: int) -> int:
        res = 0
        curr = 0.1
        flag = False
        if x < 0:
            flag = True
            x = -x
        a = x

        while a:
            a //= 10
            curr *= 10
        
        #print(curr, x)
        
        while x:
            res += curr * (x % 10)
            x //= 10
            print(res, x)
            curr /= 10
        
        if res >= (1 << 31):
            return 0
        return int(res) if not flag else -int(res)