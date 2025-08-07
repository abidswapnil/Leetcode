class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        l = len(nums)
        if l == 1:
          return nums
        
        arr1 = self.sortArray(nums[:l//2])
        arr2 = self.sortArray(nums[l//2:])

        return merge(arr1, arr2)
        
    def merge(a, b):
      i, j, merged_arr = 0, 0, []
      
      while i < len(a) and j < len(b):
        if a[i] <= b[j]:
          merged_arr.append(a[i])
          i += 1
        else:
          merged_arr.append(b[j])
          j += 1
          
      if i < len(a): merged_arr.extend(a[i:])
      elif j < len(b): merged_arr.extend(b[j:])
      
      return merged_arr