class Solution(object):
  def transpose(self, matrix):
    row, col=0,0
    
    cols = []
    transpose = []
    
    while col < len(matrix[0]):
      while row < len(matrix):
        cols.append(matrix[row][col])
        row +=1
      transpose.append(cols)
      cols = []
      col+=1; row = 0
      
    return transpose

  
s = Solution()
print(s.transpose(matrix = [[1,2,3],[4,5,6]]))