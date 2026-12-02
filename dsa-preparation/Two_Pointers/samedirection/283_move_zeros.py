"""
Leetcode 283 - Move Zeroes

Pattern : Two Pointers : Same Direction
"""

nums = [0,1,2,0,0,0,3,4,5,0]
print(nums)
def move_zeros(nums):
    slow=0
    for fast in range(0,len(nums)):
        if nums[fast]!=0:
            nums[slow]=nums[fast]
            slow+=1
    nums[slow:]=[0] * (len(nums)-slow)
    print(nums)
    return nums[:slow]

print(move_zeros(nums))

# === Revision Notes ===
# Pattern: Two Pointers — Same Direction (Fast/Slow Read-Write Partition)
# Method:
#   - `fast` scans every index; whenever nums[fast] != 0, writes nums[slow] = nums[fast]
#     and advances `slow`.
#   - Fills the remaining tail nums[slow:] with zeros via slice assignment.
# Time Complexity: O(N) — single scan + linear tail zero-fill.
# Space Complexity: O(1) auxiliary for pointers ([0] * (len(nums) - slow) temporarily allocates O(N)).
# ======================
