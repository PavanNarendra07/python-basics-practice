nums  = list(map(int, input("Enter the number of values to sum and average: ").split()))
count = len(nums)
total = 0
for x in nums:
    total += x
Average = total // count
print("Sum of given numbers : ", total)
print("Average of given numbers : ", Average)