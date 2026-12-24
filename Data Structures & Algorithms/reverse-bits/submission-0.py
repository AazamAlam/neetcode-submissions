class Solution:
    def reverseBits(self, n: int) -> int:
        total = 0
        curr = 31
        while n:
            total += (n & 1) * (1 << curr)
            curr -= 1
            n //= 2
        return total
