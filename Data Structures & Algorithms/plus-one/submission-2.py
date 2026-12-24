class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        i = len(digits) - 1
        carry = 1
        while i >= 0 and carry:
            digits[i] += carry
            if digits[i] == 10:
                digits[i] = 0 #carry stays 1
            else:
                carry = 0 #carry set to 0
                break
            i -= 1

        if i == -1 and carry:
            digits = [1] + digits

        return digits
