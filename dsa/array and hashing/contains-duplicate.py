# nums = [10, 20, 30, 10]
# ans = true, 10 comes twice

def containsDuplicate(nums: list[int]) -> bool:
    seen: set[int] = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False

ans = containsDuplicate([10, 20, 30, 0])
print(ans)

'''
steps
1. Initialize an empty Set (seen).
2. Loop through each number x in nums.
3. If x is already in seen, immediately return true.
4. Otherwise, add x to seen.
5. If the loop finishes without finding duplicates, return false
'''