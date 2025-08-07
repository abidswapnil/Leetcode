class Solution:
    def kthSmallestPrimeFraction(self, arr: List[int], k: int) -> List[int]:
      ans = []
      for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
          heapq.heappush(ans, [arr[i] / arr[j], arr[i], arr[j]])
      
      for i in range(k-1):
        heapq.heappop(ans)

      return ans[0][1:]