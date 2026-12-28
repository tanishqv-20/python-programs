#While Loops
# count = 1
# while count <= 5 :
#     print("hello")
#     count += 1

#     i = 1
#     while i <= 5 :
#         print("hello")
#         i += 1

#practice question1
# i = 1
# while i <= 100:  
#         print(i)
#         i += 1

#Ques2
# i = 100
# while i >= 1:  #stopping condition
#     print(i)
#     i -= 1

#Ques3
# n = int(input("enter number :"))
# i = 1
# while i <= 10:
#     print(n*i)
#     i += 1

#ques4
# nums = [1,4,9,16,25,36,49,64,81,100]
# heroes = ["ironman","thor","superman","batman"]

#traverse
# i = 0
# while i < len(heroes):
#     print(heroes[i])
#     i += 1

# idx = 0
# while idx < len(nums):
#     print(nums[idx]) #nums[0], nums[1], nums[2]..
#     idx += 1

#Ques5
# nums = [1,4,9,16,25,36,49,64,81,100,]

# x = 25

# i = 0
# while i < len(nums):
#     if(nums[i] == x):
#         print("FOUND at idx", i)
        
#     else:
#         print("finding..")
#         i += 1
    

#break method
# i = 0
# while i <= 5:
#     if(i == 3):
#         i += 1
#         break
#     print(i)
#     i += 1
#     print("End of loop")

#continue method
i = 1
while i <= 10:
    if(i%2 != 0):  #(!= for Even,== for Odd)
        i += 1
        continue #skip
    print(i)
    i += 1