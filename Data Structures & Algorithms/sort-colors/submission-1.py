class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        # counting sort: count frequencies + their offset in final array (prefix sum)
        freqs = [0] * 3
        for num in nums:
            freqs[num] += 1
        
        print(freqs)
        
        i = 0
        curr = 0
        while i < 3:
            for j in range(freqs[i]):
                nums[curr] = i
                curr += 1
            i += 1