class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        res=0
        cars=sorted(zip(position,speed),reverse=True)
        prev_time=(target-cars[0][0])/cars[0][1]
        res=1
        for pos,spd in cars[1:]:
            cur_time=(target-pos)/spd
            if cur_time>prev_time:
                res+=1
                prev_time=cur_time
        return res