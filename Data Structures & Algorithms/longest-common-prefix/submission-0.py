class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        common = strs[0]

        for string in strs[1:]:
            while(string[:len(common)] != common):
                common = common[:-1]

        return common
