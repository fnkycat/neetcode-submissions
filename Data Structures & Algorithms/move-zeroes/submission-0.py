class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        count, s = 0, []

        for i in range(len(nums)):
            if nums[i] != 0:
                s.append(nums[i])
            else:
                count += 1
                
        nums[:] = s + [0] * count
        