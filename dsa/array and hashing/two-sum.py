# nums = [2, 7, 11, 15], 
# target = 9
# output = [0, 1]

def twoSum (nums: list[int], target: int) -> list[int]: 
    seen: dict[int, int] = {}
    for i, x in enumerate(nums):
        complement = target - x
        if complement in seen:
            return [seen[complement], i]
        seen[x] = i
    return []

ans = twoSum([2, 7, 11, 15], 26)
print(ans)


'''Steps
1. Define a function taking an array of numbers and a target, returning a list of integers.
2. Declare an empty dictionary (seen) where each number is the key and its index is the value.
3. Loop through the array, tracking both the current index and value.
4. Calculate complement = target - value.
5. Check if complement is in seen. If it is, return [seen[complement], index].
6. If not, add the current element to seen with value as the key and index as the value (seen[value] = index).
7. Return an empty array [] if the loop finishes without finding a pair.

Time complexity -> O(n)
Space complexity -> O(n)
'''
