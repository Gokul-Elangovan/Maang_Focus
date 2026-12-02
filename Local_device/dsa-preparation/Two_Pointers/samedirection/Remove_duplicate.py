# Remove Duplicate 
#  [1,1,2,2,3,4,4,5,6,7]  =>  return [1,2,3,4,5,6,7]

""" Notes:
        The fast variable Scans the array 
        The slow variable stores the previous valid element
        
"""
def remove_duplicates(nums):
    slow=0
    fast=1
    for fast in range(1,len(nums)):
        if nums[slow]!=nums[fast]:
            slow+=1
            nums[slow]=nums[fast]
            
    # print(nums)
    del nums[slow+1:]
    return nums
# nums=[1,1,2,2,3,4,4,5,6,7]
nums=[1,2,3,3,4,4]
print(remove_duplicates(nums))

# === Revision Notes ===
# Pattern: Two Pointers — Same Direction (Fast/Slow Read-Write)
# Method:
#   - `slow` tracks the last confirmed unique element; `fast` scans from index 1 onward.
#   - Whenever nums[slow] != nums[fast], increments `slow` and writes nums[slow] = nums[fast].
#   - Truncates trailing duplicates in-place with `del nums[slow + 1:]`.
# Time Complexity: O(N) — single forward scan + O(N) tail slice deletion.
# Space Complexity: O(1) — in-place array modification.
# ======================