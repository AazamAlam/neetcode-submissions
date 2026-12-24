class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_letters = {}
        t_letters = {}

        for char in s:
            s_letters[char] = 1 + s_letters.get(char, 0);

        for char in t:
            t_letters[char] = 1 + t_letters.get(char, 0);

        return s_letters == t_letters