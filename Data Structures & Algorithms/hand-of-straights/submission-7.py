class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        freq = defaultdict(int)
        for h in hand:
            freq[h] += 1

        for num in hand:
            curr = num

            while curr - 1 in freq:
                curr -= 1 #beginning of the sequence with hand
            
            while curr <= num:
                while freq[curr] > 0: #remove as many groups starting with curr
                    for i in range(curr, curr + groupSize):
                        freq[i] -= 1
                        if freq[i] < 0:
                            return False
                curr += 1 # shift curr ahead
        return True
