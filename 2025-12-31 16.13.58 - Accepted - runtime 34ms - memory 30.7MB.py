class Solution:
    def maximizeGreatness(self, nums: List[int]) -> int:
        # Sort and greedily match
        nums.sort()
        greatness = 0
        j = 0  # Pointer to elements being beaten
        
        for i in range(len(nums)):
            if nums[i] > nums[j]:
                greatness += 1
                j += 1
        
        return greatness