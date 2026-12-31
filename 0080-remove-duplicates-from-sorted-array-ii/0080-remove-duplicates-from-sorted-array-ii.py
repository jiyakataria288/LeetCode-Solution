class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if len(nums) <= 2:
            return len(nums)
        
        k = 2  # Write pointer; first 2 elements are always valid
        
        for i in range(2, len(nums)):
            # Only keep nums[i] if it differs from the element two positions back
            if nums[i] != nums[k - 2]:
                nums[k] = nums[i]
                k += 1
                
        return k
        