class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        split = s.split(" ")

        for split in split[::-1]:
            print(split)
            if split:
                return len(split)
        
        return 0
        