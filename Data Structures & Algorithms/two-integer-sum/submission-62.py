class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        mpp = {} # value = index, key = nums[i]


        for i in range(len(nums)):
            moreNeeded = target - nums[i]

            if moreNeeded in mpp:
                return [mpp[moreNeeded], i]


            mpp[nums[i]] = i

        return [-1, -1]
