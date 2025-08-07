class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
      ls = nums.copy()
      rs = nums.copy()[::-1]
      stack = []
      
      for i in range(len(ls)):
        if not i:
          ls.insert(i, i)
        else: ls[i] += ls[i-1]
      
      for j in range(len(rs)):
        if not j:
          rs.insert(j, j)
        else:
          rs[j] += rs[j-1]
      
      ls.pop()
      rs.pop()
      
      for i, j in zip(ls, rs[::-1]):
        stack.append(abs(i-j))
    
      return stack 