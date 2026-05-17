class Solution:
    def secondHighest(self, s: str) -> int:
        nums = set()

        # Traverse every character
        for ch in s:

            # Check if character is digit
            if ch.isdigit():

                # Convert digit string to integer and add to set
                nums.add(int(ch))

        # Sort digits in descending order
        nums = sorted(nums, reverse=True)

        # If second highest digit does not exist
        if len(nums) < 2:
            return -1

        # Return second highest digit
        return nums[1]


# -------- User Input --------

s = input("Enter the string: ")

obj = Solution()

result = obj.secondHighest(s)

print("Second Highest Digit:", result)