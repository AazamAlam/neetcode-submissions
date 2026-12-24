class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        left = 0
        right = k - 1

        curr = 0
        for block in blocks[:k]:
            curr += int(block == "B")
        
        best = curr
        print(curr)

        while right + 1 < len(blocks):
            curr -= int(blocks[left] == "B")
            curr += int(blocks[right + 1] == "B")
            left, right = left + 1, right + 1
            print(curr)
            
            best = max(curr, best)
        
        return k - best