class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [] #height, index [(7, 0)]
        largest = 0
        left_index = 0
        
        for i in range(len(heights)):
            left_index = i
            while stack and stack[-1][0] > heights[i]:
                _, left_index = stack.pop()
                #print(left_index)

            if not stack or stack[-1][0] < heights[i]: #don't change the index of the lowest one
                stack.append((heights[i], left_index))

            for height, index in stack: #every bottleneck resulting height
                largest = max(largest, height * (i - index + 1))
            #print(stack)
        
        return largest

            