class Twitter:

    def __init__(self):
      self.feed = defaultdict()
      self.users = defaultdict()
      self.tweet = []

    def postTweet(self, userId: int, tweetId: int) -> None:
      if userId in self.feed: self.feed[userId] += [tweetId]
      else: self.feed.setdefault(userId, [tweetId])

      self.tweet += [tweetId]
      

    def getNewsFeed(self, userId: int) -> List[int]:
      userFeed, finalFeed = [], []

      if userId in self.feed:
        userFeed += self.feed[userId]

      if userId in self.users:
        for followeeId in self.users[userId]:
          if followeeId in self.feed: userFeed += self.feed[followeeId]

      for news in self.tweet:
        if news in userFeed: finalFeed += [news]

      return finalFeed[-10:][::-1]  

    def follow(self, followerId: int, followeeId: int) -> None:
      if followerId in self.users: self.users[followerId] += [followeeId]
      else: self.users.setdefault(followerId, [followeeId])
        
    def unfollow(self, followerId: int, followeeId: int) -> None:
      if followerId in self.users:
        idx = self.users[followerId].index(followeeId)
        self.users[followerId].pop(idx)
        


# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)