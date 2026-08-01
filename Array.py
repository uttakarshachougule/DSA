#Q1  Third Maximum Number(leetcode 414)
def thirdMax(self, nums: List[int]) -> int:
  S=sorted(set(nums),reverse=True)
  if len(S)<3:
    return S[0]
  return S[2]
