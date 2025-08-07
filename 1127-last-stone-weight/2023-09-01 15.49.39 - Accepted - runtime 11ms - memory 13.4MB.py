class Solution(object):
  def lastStoneWeight(self, stones):
    l = len(stones)
    stones.sort()


    while l >= 1:
      if l == 1:
        return stones.pop()

      pair = stones[l-2:]
      diff = pair[1] - pair[0]

      stones = stones[:l-2]
      stones.append(diff)
      
      stones.sort()
      l = len(stones)
    return 0

s = Solution()
print(s.lastStoneWeight(stones =  [1,1]))
