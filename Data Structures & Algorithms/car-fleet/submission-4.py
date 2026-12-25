class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars=sorted(zip(position,speed),reverse=True)
        times=[(target-pos)/spd for pos,spd in cars]
        prev=0
        res=0
        for time in times:
            if time>prev:
                prev=time
                res+=1
        return res