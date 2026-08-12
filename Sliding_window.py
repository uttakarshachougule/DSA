# Maximum Average Subarray I (leetcode 643)
def findMaxAverage(self, nums: List[int], k: int) -> float:
  n=len(nums)
  window=sum(nums[:k])
  max_avg=window/k
  for i in range(k,n):
    # here nums[i] is new element entering and nums[i-k] is old element leaving 
    window+=nums[i]-nums[i-k]
    avg=window/k
    if max_avg<avg:
      max_avg=avg
  return max_avg 
