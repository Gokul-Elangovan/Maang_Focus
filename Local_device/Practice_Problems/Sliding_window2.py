# Same kind of problem 

# Maximum Sum of a Subarray of Size K

def max_sum_subarray(nums,k):

    window_size=sum(nums[:k])
    max_value=window_size

    for right in range(k,len(nums)-1):
        window_size+=nums[right]
        window_size-=nums[right-k]
        print(right,k)
        max_value=max(max_value,window_size)
    return max_value

nums = [4, 2, 10, 3, 8, 1, 5]
k = 3
result=max_sum_subarray(nums,k)
print(result)

# === Revision Notes ===
# Pattern: Fixed-Size Sliding Window
# Method:
#   - Initializes `window_size = sum(nums[:k])` and slides `right` forward by adding
#     nums[right] and subtracting nums[right - k], tracking `max_value`.
#   - Revision Note: loop uses `range(k, len(nums) - 1)`, which stops one index early
#     and skips the final window ending at `len(nums) - 1` (use `len(nums)` instead).
# Time Complexity: O(N) — linear single pass after initial k-element sum.
# Space Complexity: O(1) — scalar tracking variables only.
# ======================