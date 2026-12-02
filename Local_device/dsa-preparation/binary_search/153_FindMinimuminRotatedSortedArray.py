"""
153. Find Minimum in Rotated Sorted Array
Input: nums = [4,5,6,7,0,1,2]
Output: 0
Explanation: The original array was [0,1,2,4,5,6,7] and it was rotated 4 times.

"""

class Solution:
    def findMin( nums: list[int]) -> int:
        left = 0
        right = len(nums) - 1

        while left < right:
            if nums[left]<nums[right]:
                return nums[left]
            # break
            mid = (left + right) // 2

            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid

        return nums[left]


nums=[4,5,6,7,0,1,2]
nums=[1,2,-1,0]
# nums=[11,13,15,17]
nums=[1,2,3,4,5]
nums=[1,2,-1,0]
# nums=[1,2,3,4,5]

res=Solution.findMin(nums)
print(res)