class CountSquares:

    def __init__(self):
        self.mp=defaultdict(lambda:defaultdict(int))

    def add(self, point: List[int]) -> None:
        x,y=point
        self.mp[x][y]+=1        

    def count(self, point: List[int]) -> int:
        x1,y1=point
        if x1 not in self.mp: return 0
        res=0
        for y2 in self.mp[x1]:
            if y1==y2: continue
            side=y2-y1
            x3,x4=x1+side,x1-side
            res+=self.mp[x1][y2]*self.mp[x3][y2]*self.mp[x3][y1]
            res+=self.mp[x1][y2]*self.mp[x4][y2]*self.mp[x4][y1]
        return res

