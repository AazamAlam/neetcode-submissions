class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}

        for string in strs:
            anagram = {}
            
            for char in string:
                anagram[char] = 1 + anagram.get(char, 0)

            key = tuple(sorted(anagram.items()))
            anagrams[key] = [string] + anagrams.get(key, [])

        result = []
        for string in anagrams.values():
            result += [string]

        return result

#this is kind of messy (anagrams must be arranged first in order and then casted to a tuple