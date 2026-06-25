nums = [4, 6, 2, 7, 11, 15]
target = 9

past = 0
#ipast = 0

for c in nums:
    if (c + past) == target:
        print(nums.index(past),",", nums.index(c))
    past = c
    #ipast = nums.index(c) #anterior 

#completado