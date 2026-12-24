class Solution:
    def getSum(self, a: int, b: int) -> int:
        curr = 1
        res = 0
        carry = 0
        while (a or b or carry) and curr < 4096:
            x, y = (a & 1), (b & 1)
            print(x, y, carry)
            digit = int (((x) & (not y ^ carry)) or ((not x) & (y ^ carry)))
            carry = (not x and (y and carry)) or (x and (y or carry))
            print(carry, digit)
            res |= (digit * curr)
            curr <<= 1
            a //= 2
            b //= 2
            print(res)
            #print (a, b)
            #break
        print(carry)
        print(res, curr)
        if res > 2048:
            return res - curr
        return res