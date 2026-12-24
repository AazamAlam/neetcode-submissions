class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        print(nums)
        triples = set()

        # -2 -1 0 1 2 3
        for i in range(len(nums)):
            num = nums[i]
            l = 0
            r = len(nums) - 1

            while (l < i and i < r):
                val = nums[l] + nums[r] + num
                
                if val < 0:
                    l += 1
                elif val > 0:
                    r -= 1
                else:
                    triples.add(tuple(sorted([nums[l], nums[r], nums[i]]))) #avoids duplication O(1)
                    l += 1
                    r-=1

        return list(triples)