class Solution:
    def maximumValue(self, strs: List[str]) -> int:
      for i in range(len(strs)):
        strs[i] = int(strs[i]) if strs[i].isnumeric() else len(strs[i])
    
      return max(strs)