""""
Solution  : 

"""

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left=0
        right=len(nums)-1
        
        while left<=right:
            mid=(left+right)//2
            # print(left,right)
            # print(mid)
            if nums[mid]==target:
                return mid
            elif nums[mid]<target:
                # print(nums[mid])
                left=mid+1
                
            elif nums[mid]>target:
                right=mid-1
            
        return -1

num = [-1,0,3,5,9,12]
# num=[8]
# num=[9]
# num=[10]
num=[10,20]
res=Solution.search(0,num,20)
print(res)

# === Revision Notes ===
# Pattern: Classic Binary Search (Closed Interval [left, right])
# Method:
#   - Initializes left = 0 and right = len(nums) - 1.
#   - While left <= right, computes mid = (left + right) // 2:
#     returns mid if nums[mid] == target, moves left = mid + 1 if nums[mid] < target,
#     or moves right = mid - 1 if nums[mid] > target; returns -1 if not found.
# Time Complexity: O(log N) — search range is halved on every comparison.
# Space Complexity: O(1) — constant extra pointer variables.
# ======================