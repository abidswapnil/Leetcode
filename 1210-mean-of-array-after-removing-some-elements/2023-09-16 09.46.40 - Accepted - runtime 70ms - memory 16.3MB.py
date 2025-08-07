class Solution:
  def trimMean(self, arr: list[int]) -> float:
    arr.sort()
    l = len(arr)
    
    new_arr = [arr[i] for i in range(l) if 5*l/100 <= i <= l-1-(5*l/100)]
    
    return (sum(new_arr)) / len(new_arr)
  
s = Solution()
print(s.trimMean(arr = [6,2,7,5,1,2,0,3,10,2,5,0,5,5,0,8,7,6,8,0]))

#[0, 0, 0, 0, 1, 2, 2, 2, 3, 5, 5, 5, 5, 6, 6, 7, 7, 8, 8, 10]