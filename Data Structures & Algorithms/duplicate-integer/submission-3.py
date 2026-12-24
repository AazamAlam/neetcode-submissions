class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
         listofnums = []
         for num in nums:
            if num not in listofnums:
                listofnums.append(num)
            else:
                return True
         print(listofnums)
         return False

#Time complexity: O(n^2), iterates through each term once and scans through the listofnums
#Space complexity: O(n), each term stored in either list