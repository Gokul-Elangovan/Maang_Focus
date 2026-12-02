""""

33. Search in Rotated Sorted Array


Example 1:

Input: nums = [4,5,6,7,0,1,2], target = 0
Output: 4

Example 2:

Input: nums = [4,5,6,7,0,1,2], target = 3
Output: -1

"""


def rotated_Array_search( nums: list[int], target: int):
    left=0
    right=len(nums)-1
    while left<=right:
        mid=(left+right)//2
        # print(nums[mid],mid)
        # print(nums[left],nums[right],mid)
        # print(nums[mid])
        if nums[mid]==target:
            # print(mid)
            return mid

        elif nums[left] <= nums[mid]:  # Left half is sorted
            print("left sorted array")
            
            if nums[left] <= target <= nums[mid]:
                right = mid - 1
                
            else:
                left = mid + 1
        else:  # right half is sorted
            print("Right sorted array")
            if nums[right] >= target >= nums[mid]:
                        left = mid + 1
            else:
                        right = mid - 1
    return -1
        


nums = [4,5,6,7,8,0,1,2]
nums=[6,7,8,1,2,3,4,5]
# nums=[1]
target = 1
# nums=[5,1,3]

result = rotated_Array_search(nums,target)

print(result)

# === Revision Notes ===
# Pattern: Modified Binary Search (Rotated Sorted Array)
# Method:
#  1. Identify which half (left or right) is sorted.
# 2. Check whether the target falls within the sorted half's range.
# 3. If it fits, search that half; otherwise, search the other half.
# 4. Update `left = mid + 1` or `right = mid - 1` accordingly.
# Time Complexity: O(log N) — halves the search space each iteration.
# Space Complexity: O(1) — constant pointer variables only.
# ======================

