class Solution:
    def isHappy(self, n: int) -> bool:
        nums = set()
        while n not in nums:
            nums.add(n)
            total = 0
            while n:
                total += (n % 10) ** 2
                n //= 10
            n = total
        
        return n == 1