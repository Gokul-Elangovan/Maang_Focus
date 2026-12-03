class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        # nums = [5,7,7,8,8,10]

        left=0
        right=len(nums)
        first=-1
        last=-1
        while left<right:
            mid=(left+right)//2

            if nums[mid]<target:
                left=mid+1
            elif nums[mid]==target:
                first=mid
                right=mid
            elif nums[mid]>target:
                right=mid
        left=0
        right=len(nums)
        while left<right :
            mid =(left+right)//2

            if nums[mid]<target:
                left=mid+1
            elif nums[mid]==target:
                last=mid
                left=mid+1
            elif nums[mid]>target:
                right=mid
        
        return first,last