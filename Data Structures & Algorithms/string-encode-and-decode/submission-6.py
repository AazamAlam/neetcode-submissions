class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for s in strs:
            encoded_string += str(len(s)) + "#" + s
        return encoded_string

    def decode(self, s: str) -> List[str]:
        flag = True #length mode
        length = 0
        res = []
        i = 0
        while i < len(s):
            if s[i] == "#":
                flag = False
                i += 1
            if flag:
                length = length * 10 + int(s[i])
                i += 1
            else:
                res.append(s[i: i + length])
                i += length
                length = 0
                flag = True
        
        return res