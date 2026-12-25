class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        res=0
        cars=sorted(set(zip(position,speed)))
        times=[(target-position)/speed for position,speed in cars]
        res=0
        while times:
            time=times.pop()
            while times and time>=times[-1]:
                times.pop()
            res+=1
        return res