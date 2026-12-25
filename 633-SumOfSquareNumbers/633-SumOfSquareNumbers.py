# Last updated: 12/25/2026, 4:10:10 PM
class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        nums=[]
        i=0
        while i*i<=c:
            nums.append(i*i)
            i+=1
        st=set()
        if c%2==0 and c//2 in nums: return True
        for num in nums:
            if (c-num) in st: return True
            st.add(num)
        return False