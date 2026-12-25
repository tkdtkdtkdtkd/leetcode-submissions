class CountSquares:

    def __init__(self):
        self.mp=defaultdict(int)

    def add(self, point: List[int]) -> None:
        x,y=point
        self.mp[(x,y)]+=1

    def count(self, point: List[int]) -> int:
        qx,qy=point
        res=0
        for x,y in self.mp.keys():
            if abs(x-qx)==abs(y-qy)!=0:
                if (x,qy) in self.mp and (qx,y) in self.mp:
                    res+=self.mp[(x,y)]*self.mp[(x,qy)]*self.mp[(qx,y)]
        return res

