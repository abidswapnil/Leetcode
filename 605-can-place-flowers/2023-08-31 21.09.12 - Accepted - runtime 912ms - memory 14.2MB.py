class Solution(object):
  def canPlaceFlowers(self, flowerbed, n):
    full_plot = [j for j in range(len(flowerbed)) if bool(flowerbed[j])]
    temp_idx = 0

    for i in range(len(flowerbed)):
      if not i:
        if not flowerbed[i] and all(idx not in full_plot for idx in (i - 1, i + 1)):
          full_plot.append(i)
          n -=1
      else:
        if not flowerbed[i] and all(idx not in full_plot for idx in (i - 1, i + 1)):
          full_plot.append(i)
          n -=1

    if n<=0:
      return True
    return False

s = Solution()
print(s.canPlaceFlowers(flowerbed = [1,0,0,0,1], n = 1))

# flowerbed = [1,0,0,0,1,0,0], n = 1