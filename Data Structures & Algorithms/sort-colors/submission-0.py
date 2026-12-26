class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        sorted = 0
        color = 0
        if nums[sorted] != color:
            for i in range(0, len(nums)):
                if nums[i] == color:
                    nums[0], nums[i] = nums[i], nums[0]
                    sorted += 1
                    break

        while color <= 2:
            for i in range(sorted, len(nums)):
                if nums[i] == color:
                    nums[sorted], nums[i] = nums[i], nums[sorted]
                    sorted += 1
            color += 1