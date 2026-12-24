class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        string = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        res = ""

        while columnNumber != 0:
            print(columnNumber)
            res += string[columnNumber % 26 - 1]
            if columnNumber == 26:
                return res[::-1]
            columnNumber //= 26
        
        return res[::-1]