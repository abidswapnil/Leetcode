class Solution:
  def diagonalSum(self, mat: list[list[int]]) -> int:
    i, j, sum = 0, len(mat[0])-1, 0
    for row in mat:
      sum += row[i] if i == j else row[i] + row[j]
      i +=1
      j -=1
    
    return sum

s = Solution()
print(s.diagonalSum(mat = [[5]]))
