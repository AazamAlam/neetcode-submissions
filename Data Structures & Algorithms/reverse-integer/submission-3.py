class Solution:
    def reverse(self, x: int) -> int:
        MIN = -2147483648
        MAX = 2147483647

        res = 0

        #print(int(-1/10), -1//10)

        while x:
            digit = int(math.fmod(x,10))
            x = int (x/10)
            res = res * 10 + digit
        #print(res)
        if (res // 10 > MAX // 10 or res == MAX//10 and res % 10 > MAX % 10):
            return 0
        #print(res, MIN, res < MIN)
        if (res // 10 < MIN//10 or res == MIN//10 and res % 10 < MIN % 10):
            return 0
        
        return res