class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
      ar={}
      for i in range(len(nums)):
        c = target - nums[i]
        if c in ar:
            return [ar[c],i]
        ar[nums[i]] = i
