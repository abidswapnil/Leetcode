class Solution(object):
  def isOneBitCharacter(self, bits):
    l = []
    i = 0
    j = len(bits)

    while i < j:
      if bits[i] == 1:
        l.append([bits[i], bits[i+1]])
        i +=2
      else:
        l.append([bits[i]])
        i+=1
    return len(l[-1]) == 1

s = Solution()
print(s.isOneBitCharacter(bits = [1,0,0]))
#1,1,0,0,1,0