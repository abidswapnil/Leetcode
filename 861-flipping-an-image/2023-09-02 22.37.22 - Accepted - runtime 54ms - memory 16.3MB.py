class Solution:
  def flipAndInvertImage(self, image):
    flipped = [row[::-1] for row in image]
    for r in flipped:
      for i in range(len(r)):
        if r[i] : r[i] = 0
        elif not r[i]: r[i] = 1
          
    return flipped    
    
s = Solution()
print(s.flipAndInvertImage(image = [[1,1,0,0],[1,0,0,1],[0,1,1,1],[1,0,1,0]]))


