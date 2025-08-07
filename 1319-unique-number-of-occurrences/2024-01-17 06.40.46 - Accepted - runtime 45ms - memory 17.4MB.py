class Solution:
    def uniqueOccurrences(self, arr: List[int]) -> bool:
      occur = {}
      
      for n in arr:
        occur[n] = occur.get(n, 0) + 1
        
      return len(occur.values()) == len(set(occur.values()))