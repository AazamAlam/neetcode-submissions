class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        freq = defaultdict(int)
        for h in hand:
            freq[h] += 1
        
        cards = sorted(freq.keys())
        count = 0
        while count < len(hand)/ groupSize:
            low = cards[0]
            #print(low, freq)
            for i in range(low, low + groupSize):
                freq[i] -= 1
                if freq[i] < 0:
                    return False
                if freq[i] == 0:
                    cards.remove(i)
            count += 1
        
        return True

            