class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}

        for string in strs:
            anagram = [0] * 26
            for char in string:
                anagram[ord(char) - ord('a')] += 1;

            anagrams[tuple(anagram)] = [string] + anagrams.get(tuple(anagram), [])
        
        """
        result = []
        for string in anagrams.values():
            result += [string]
        
        return result
        """
        return list(anagrams.values())

        ## return list(res.values) automatically makes a list of values