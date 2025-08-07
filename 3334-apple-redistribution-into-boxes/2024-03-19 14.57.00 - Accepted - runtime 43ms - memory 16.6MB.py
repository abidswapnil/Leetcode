class Solution:
    def minimumBoxes(self, apple: List[int], capacity: List[int]) -> int:
      capacity.sort(reverse=True)
      tot_apples = sum(apple)
      ans = 0
      while tot_apples > 0:
        tot_apples -= capacity[ans]
        ans += 1
      return ans