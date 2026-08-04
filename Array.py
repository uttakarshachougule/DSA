#Q1  Third Maximum Number(leetcode 414)
def thirdMax(self, nums: List[int]) -> int:
  S=sorted(set(nums),reverse=True)
  if len(S)<3:
    return S[0]
  return S[2]

#Q2 Rotate Array (Leetcode 189)
  def rotate(self, nums: List[int], k: int) -> None:
    n=len(nums)
    k=k%n
    def reverse(l,r):
      while l<r:
        nums[l],nums[r]=nums[r],nums[l]
        l+=1
        r-=1
reverse(0,n-1)
reverse(0,k-1)
reverse(k,n-1)


#Q3 Best Time to Buy and Sell Stock (leetcode 121)
def maxProfit(self, prices: List[int]) -> int:
  n=len(prices)
  buy=prices[0]
  sell=0
  for i in range(n):
    if prices[i]<buy:
      buy=prices[i]
               
    else:
      profit=prices[i]-buy
      if profit>sell:
        sell=profit
  return sell 

#Q4 Best Time to Buy and Sell Stock II (leetcode 122)
def maxProfit(self, prices: List[int]) -> int:
  n=len(prices)
  profit=0
  for i in range(n-1):
    if prices[i]<prices[i+1]:
      profit+=prices[i+1]-prices[i]
  return profit


#Q5 
