class Solution:
    def minStoneSum(self, piles: List[int], k: int) -> int:
      piles[:] = [-x for x in piles]
      heapq.heapify(piles)

      while k > 0:
        x = heapq.heappop(piles)
        heapq.heappush(piles, x//2)
        k -= 1
      
      return -(sum(piles))
