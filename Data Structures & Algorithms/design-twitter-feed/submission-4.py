class Tweet:
    def __init__(self,userId,tweetId,time):
        self.userId=userId
        self.tweetId=tweetId
        self.time=time

class Twitter:

    def __init__(self):
        self.userId_to_tweet=defaultdict(list)
        self.time=0
        self.userId_to_follows=defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time+=1
        self.userId_to_tweet[userId].append(Tweet(userId,tweetId,self.time))

    def getNewsFeed(self, userId: int) -> List[int]:
        max_heap=[]
        list_of_users=[userId]+list(self.userId_to_follows[userId])
        for user in list_of_users:
            i=len(self.userId_to_tweet[user])-1
            k=10
            while i>=0 and k:
                tweet=self.userId_to_tweet[user][i]
                heapq.heappush(max_heap,(-tweet.time,tweet.tweetId))
                i-=1
                k-=1
        res=[]
        k=10
        while k and max_heap:
            k-=1
            res.append(heapq.heappop(max_heap)[1])
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.userId_to_follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId not in self.userId_to_follows[followerId]:
            return
        self.userId_to_follows[followerId].remove(followeeId)
