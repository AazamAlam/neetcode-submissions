class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        freq = defaultdict(int)
        for h in hand:
            freq[h] += 1
        
        cards = sorted(freq.keys())
        j = 0
        count = 0
        while count < len(hand)/ groupSize:
            while freq[cards[j]] == 0:
                j += 1
            low = cards[j]
            for i in range(low, low + groupSize):
                freq[i] -= 1
                if freq[i] < 0:
                    return False
            count += 1
        
        return True

            