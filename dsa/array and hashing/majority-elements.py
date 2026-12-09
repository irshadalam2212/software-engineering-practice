# Boyer-Moore Voting
# Input: nums = [3,2,3]
# Output: 3

def majorityElements(nums: list[int]) -> int:
    candidate = 0
    count = 0

    for num in nums:
        if count == 0:
            candidate = num
        count += 1 if num == candidate else -1

    return candidate

print(majorityElements([2,2,2,1,1,1,3,4,5,2,2,2,1, 1, 1, 1, 1, 1, 1]))

'''
steps
  nums = [2, 2, 1, 1, 1, 2, 2] (length 7, majority needs > 3 appearances)
• num = 2: count was 0 → candidate = 2, count = 1
• num = 2: matches candidate → count = 2
• num = 1: doesn't match → count = 1
• num = 1: doesn't match → count = 0 (votes canceled out!)
• num = 1: count is 0 → candidate = 1, count = 1
• num = 2: doesn't match → count = 0
• num = 2: count is 0 → candidate = 2, count = 1
• Result: Returns 2.'''