class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        unique=set(hand)
        count=Counter(hand)
        while unique:
            start=sorted(unique)[0]
            for card in range(start,start+groupSize):
                if card not in unique: return False
                count[card]-=1
                if count[card]==0: unique.remove(card)
        return True