class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for s in strs:
            length = len(s)
            if length == 0:
                encoded_string += "000" + s
            elif length < 10:
                encoded_string += "00" + str(length) + s
            elif length < 100:
                encoded_string += "0" + str(length) + s
            else:
                encoded_string += str(length) + s
        print(encoded_string)
        return encoded_string

    def decode(self, s: str) -> List[str]:
        i = 0
        decoded_strs = []
        while i < len(s):
            length = int(s[i: i + 3])
            decoded_strs.append(s[i + 3: i + 3 + length])
            i = i + 3 + length
        return decoded_strs