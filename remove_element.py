def remove_element(nums, val):
    write=0
    
    for i in range(len(nums)):
        if nums[i]!=val:
            
            nums[write]=nums[i]

            write+=1

    for i in range(write, len(nums)):
        nums[i]="_"


    return nums, write
    

res = remove_element(nums=[2,3,4,1,4], val = 4 )

print(res)
