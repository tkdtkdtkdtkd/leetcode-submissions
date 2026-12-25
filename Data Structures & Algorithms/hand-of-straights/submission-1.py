class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand)%groupSize!=0: return False
        count=Counter(hand)
        for card in sorted(count.keys()):
            if count[card]>0:
                needed=count[card]
                for rem_cards in range(card+1,card+groupSize):
                    if count[rem_cards]<needed:
                        return False
                    count[rem_cards]-=needed
        return True