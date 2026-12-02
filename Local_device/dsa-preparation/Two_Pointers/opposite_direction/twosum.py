# Two Sum  = > finding the the sum of two nums is equal to target sum
# Example : [2, 7, 11, 15], target = 9 => [0, 1]


print("Two Sum Problem")

nums=[2, 7, 11, 15]


# print(left,right)

def TwoSum(nums):
    left=0
    right=len(nums)-1
    target=21
    while left < right :
        sum=nums[left]+nums[right]
        if sum==target:
            return left,right
        elif sum>target:
            right-=1
        elif sum<target:
            left+=1
    return "No Found"
print(TwoSum(nums))

# === Revision Notes ===
# Pattern: Two Pointers — Opposite Direction (Sorted Array Variant)
# Method:
#   - Places left = 0 and right = len(nums) - 1 at opposite ends of a sorted list.
#   - Compares nums[left] + nums[right] against target: returns (left, right) on match,
#     decrements right if sum > target, or increments left if sum < target.
# Time Complexity: O(N) — single inward pass (assumes input is already sorted).
# Space Complexity: O(1) — constant pointer variables only.
# ======================
