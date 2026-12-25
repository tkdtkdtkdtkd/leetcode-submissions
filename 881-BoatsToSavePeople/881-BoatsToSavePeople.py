# Last updated: 12/25/2026, 4:09:31 PM
class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        count=0
        people.sort()
        l,r=0,len(people)-1
        while l<=r:
            if people[l]+people[r]<=limit:
                l+=1
                r-=1
            else:
                r-=1
            count+=1
        return count
