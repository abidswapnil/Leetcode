class Solution(object):
  def minDeletionSize(self, strs):
    col = ''
    row = []
    i,j,c = 0,0,0
    
    while i < len(strs):
      col += strs[i][j]
      i+=1
      if i == len(strs):
        i = 0; j+=1
        row.append(col)
        col = ''
        if j == len(strs[0]):
          break
    
    for chars in row:
      if sorted(chars) != list(chars):
        c+=1
    return c
    
  
s = Solution()
print(s.minDeletionSize(strs = ["zyx","wvu","tsr"]))