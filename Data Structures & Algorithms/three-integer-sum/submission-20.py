class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        result = []

        nums.sort()

        for i in range(len(nums)-2):
            

            left = i + 1
            right = len(nums) - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if total == 0:
                    triplets_sorted = sorted([nums[i], nums[left], nums[right]])

                    if triplets_sorted not in result:
                        result.append(triplets_sorted)

                    left +=1
                    right -= 1

                elif total < 0:
                    left += 1

                else:
                    right -= 1

        return result