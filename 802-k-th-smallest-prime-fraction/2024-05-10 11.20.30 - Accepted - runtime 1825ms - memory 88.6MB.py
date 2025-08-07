class Solution:
    def kthSmallestPrimeFraction(self, arr: List[int], k: int) -> List[int]:
      ans = []
      for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
          heapq.heappush(ans, [arr[i] / arr[j], arr[i], arr[j]])
      
      return sorted(ans)[k-1][1:]