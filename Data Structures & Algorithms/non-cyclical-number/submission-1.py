class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        while n != 1:
            if n in seen:
                return False

            seen.add(n)

            nums = list(map(int, str(n)))
            count = 0

            for i in range(len(nums)):
                count += nums[i] ** 2

            n = count
        
        return True