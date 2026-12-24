class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1

        best = (r - l) * min(heights[l], heights[r])
        print(best)

        while (l < r):
            if (heights[l] < heights[r]):
                counter = 1
                while(l + counter < r and heights[l + counter] <= heights[l]):
                    counter += 1
                l += counter
                curr = (r - l) * min(heights[l], heights[r])
            else:
                counter = 1
                while(l < r - counter  and heights[r - counter] <= heights[r]):
                    counter += 1
                r -= counter
                curr = (r - l) * min(heights[l], heights[r])
            
            best = max(curr, best)

        return best