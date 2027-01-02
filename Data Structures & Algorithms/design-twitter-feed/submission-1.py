class Twitter:

    def __init__(self):
        self.timestamp = 0
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.timestamp+=1
        self.tweets[userId].append((self.timestamp, tweetId))
        

    def getNewsFeed(self, userId: int) -> List[int]:
        users = self.following[userId] | {userId}
        max_heap = []

        for user in users:
            user_tweets = self.tweets[user]

            if not user_tweets:
                continue

            index = len(user_tweets)-1
            timestamp, tweet_id = user_tweets[index]
            heapq.heappush(max_heap, (-timestamp, tweet_id, user, index))

        result =[]
        while max_heap and len(result)<10:
            neg_time, tweet_id, user, index = (heapq.heappop(max_heap))
            result.append(tweet_id)

            next_index = index-1
            if next_index>=0:
                timestamp, next_tweet_id = (self.tweets[user][next_index])
                heapq.heappush(max_heap, (-timestamp, next_tweet_id, user, next_index))
        return result
        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return

        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
