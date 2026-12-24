class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        members = set(arr2)
        prefix = []
        original = arr2.copy()

        freq = {}

        for num in arr1:
            freq[num] = 1 + freq.get(num, 0)

        print(arr1)
        print(members)
        basic = []
        for num in arr1:
            if num not in members:
                basic.append(num)

        arr1 = basic
        print(arr1)
        basic.sort()

        res = []

        alist = list(freq.items())
        print(alist)
        
        print(original)
        for num in original:
            res += [num] * freq[num]

        return res + basic