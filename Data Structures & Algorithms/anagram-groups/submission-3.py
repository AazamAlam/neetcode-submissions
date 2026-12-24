class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}

        for string in strs:
            anagram = [0] * 26
            for char in string:
                anagram[ord(char) - ord('a')] += 1
            
            tupgram = tuple(anagram)

            anagrams[tupgram] = anagrams.get(tupgram, []) + [string] 
        
        return list(anagrams.values())