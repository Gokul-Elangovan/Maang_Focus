# Threesum Value

"""
1. Find the number which give 0 when sum

Input: nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]


"""

def threesum():
    nums = [-1,0,1,2,-1,-4]
    # sorted array [-4, -1, -1, 0, 1, 2]
    triplets=[]

    nums.sort()
    for standard in range(0,len(nums)-2):
        if standard>0 and nums[standard]==nums[standard-1]:
            continue
        left=standard+1
        right=len(nums)-1

        while left<right:
            sum_value=nums[standard]+nums[left]+nums[right]

            if sum_value<0:
                left+=1
            elif sum_value>0:
                right-=1
            elif sum_value==0:
                triplets.append([nums[standard],nums[left],nums[right]])
                right-=1
                left+=1
                while left<right and nums[left]==nums[left-1]:
                    left+=1
                    
                while left<right and nums[right]==nums[right+1]:
                    right-=1
                    
    return triplets

# print(threesum())
print(threesum())

# === Revision Notes ===
# Pattern: Sorting + Fixed Anchor + Two Pointers (Opposite Direction) with Duplicate Skipping
# Method:
#   - Sorts nums in-place so two-pointer traversal works monotonically.
#   - Fixes anchor `standard` from 0 to len(nums) - 3, skipping duplicate anchors.
#   - Runs left = standard + 1 and right = len(nums) - 1 inward: shifts left/right on
#     sum < 0 or > 0; on sum == 0, appends triplet and skips duplicate left/right values.
# Time Complexity: O(N^2) — O(N log N) sort + O(N) anchor loop * O(N) two-pointer scan.
# Space Complexity: O(1) auxiliary (excluding output list `triplets` and Timsort internals).
# ======================