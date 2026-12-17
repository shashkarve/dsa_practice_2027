from collections import Counter
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0 :
            return False

        frequency_memo = Counter(hand)

        for x in sorted(hand):
            if frequency_memo[x] > 0 :
                for i in range(x, x + groupSize) :
                    if frequency_memo[i] > 0 :
                        frequency_memo[i] -= 1
                    else:
                        return False
        return True
                
