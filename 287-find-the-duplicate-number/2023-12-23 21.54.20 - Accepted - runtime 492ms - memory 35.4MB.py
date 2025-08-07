class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
      dic = defaultdict(int)
      
      for n in nums:
        dic[n] += 1
        if dic[n] > 1:
          return n