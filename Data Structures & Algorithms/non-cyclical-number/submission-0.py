class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        while True:
            total = 0
            while n != 0:
                digit = n % 10
                total += digit ** 2
                n //= 10
            if total == 1:
                return True
            if total in seen:
                return False
            seen.add(total)
            n = total