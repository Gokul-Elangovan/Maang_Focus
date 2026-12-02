def max_sum(nums, k):
    window_sum = sum(nums[:k])
    max_sum = window_sum

    for right in range(k, len(nums)):
        # print(max_sum)
        window_sum += nums[right]
        window_sum -= nums[right - k]

        max_sum = max(max_sum, window_sum)
        
    return max_sum


print(max_sum([2, 1, 5, 1, 3, 2], 3))
# 70

# === Revision Notes ===
# Pattern: Fixed-Size Sliding Window
# Method:
#   - Computes initial window sum `sum(nums[:k])` and sets `max_sum = window_sum`.
#   - Slides `right` from k to len(nums) - 1, adding incoming nums[right] and
#     subtracting outgoing nums[right - k], updating max_sum each step.
# Time Complexity: O(N) — O(k) initial sum + (N - k) O(1) window slides.
# Space Complexity: O(1) — scalar variables only.
# ======================