"""

189. Rotate Array

Solution: 
1. Reverse the entire array once
2. Reverse the first k element
3. reverse the elements from k to n once to restore the actual order

Time complexity  : O(N)
Space complexity : O(1)
 """


# === Revision Notes ===
# Pattern: Array Manipulation — In-Place 3-Step Reversal
# Method:
#   1. Normalize k with k = k % len(nums) (note: moving the len(nums) == 0 check
#      before k % len(nums) avoids ZeroDivisionError on an empty list).
#   2. Reverse the entire array [0, n - 1].
#   3. Reverse the first k elements [0, k - 1], then the remaining [k, n - 1].
# Time Complexity: O(N) — each element is swapped at most twice across 3 reversals.
# Space Complexity: O(1) — all swaps are done in-place using a temp variable.
# ======================

class Solution:

    def reverse(nums,left,right):
        while left<right:
            temp=nums[left]
            nums[left]=nums[right]
            nums[right]=temp
            left+=1
            right-=1
        return nums
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        k=k%len(nums)
        if len(nums)==0:
            return 
        Solution.reverse(nums,0,len(nums)-1)
        Solution.reverse (nums,0,k-1)
        Solution.reverse(nums,k,len(nums)-1)

    
        