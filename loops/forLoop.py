# for i in range(5):
#   print("hello")

# for i in range(1,6):
#   print("hehe")

# for i in range(1,6,2):
#   print("huhu")


# for i in range(2,7):
#   print(i)

# SUM OF NUMBERS:-
# total=0
# for i in range(5):
#   total=total+i
# print(total)
# SUM OF 
# total=0
# for i in range(1,20):
#   if i%2==1:
#     total=total+i
# print(total)

# # Factorial:-
# num=5
# total=1
# for i in range(5,0,-1):
#   total=total*i

# print(total)

# num=98766
# count=0
# while(num>0):
#   count=count+1
#   num=num//10

# print(count)

# # COUNT THE NUMBER,GREATER THAN 5:-
# numbers = [4, 7, 2, 9, 6, 11, 8, 3]
# count=0
# for i in numbers:
#   if(i>5):
#     count+=1
# print(count)


# COUNT THE NUMBER WHICH IS DIVSIBLE BY BOTH 2 and 3
# numbers = [12, 5, 18, 7, 20, 3, 14, 9]
# count=0
# for i in numbers:
#   if i%2 and i%3:
#     count+=1
# print(count)

# # Question: Count numbers that are greater than 20 but less than 50.

# numbers = [12, 15, 22, 30, 17, 40, 25, 50]
# count=0
# for i in numbers:
#   if(i>20 and i<50):
#     count+=1
#     print(i)

# print(count)

# # Find the sum of all numbers divisible by 3.

# numbers = [5, 12, 18, 23, 30, 7, 42, 15]
# # count=0
# sum=0
# for i in numbers:
#   if i%3==0:
#     # count+=1
#     sum+=i
#     # print(i)
# # print(count)
# print(sum)

# # Find the largest number from:
# numbers = [34, 12, 78, 5, 91, 43]
# largest=numbers[0]
# for i in numbers:
#   if i >largest:
#     largest=i
# print(largest)


# # Finding the Smallest Number:-
# numbers = [34, 12, 78, 5, 91, 43]
# smallest=numbers[0]
# for i in numbers:
#   if(i<smallest):
#     smallest=i
# print(smallest)

# # Second Largest Number:-
# numbers = [10, 50, 30, 90, 70, 20]
# largest=numbers[0]
# second_largest=None

# for i in numbers:
#   if i>largest:
#     second_largest=largest
#     largest=i
#   elif second_largest is None or i >second_largest:
#     second_largest=i

# print(largest)
# print(second_largest)



# Find:
# 1. Largest number
# 2. Second largest number
# 3. Smallest number
# 4. Second smallest number

# numbers = [15, 80, 25, 60, 95, 40]

# largest=numbers[0]
# second_largest=None
# smallest=numbers[0]
# second_smallest=None

# for i in numbers:
#   if i<smallest:
#     second_smallest=smallest
#     smallest=i
#   elif second_smallest is None or i<second_smallest:
#     second_smallest=i
#   if i>largest:
#     second_largest=largest
#     largest=i
#   elif second_largest is None or i>second_largest:
#     second_largest=i


# print(largest)
# print(second_largest)
# print(smallest)
# print(second_smallest)

# # SUM OF DIGITS:-
# number=1245
# total=0
# for n in str(number):
#   total=total+int(n)

# print(total)


# # counting vlaue in the given variable 

# number=1234567
# count=0
# for i in str(number):
#   count+=1
# print(count)

# # COUNT EVEN AN ODD DIGIT:
# number = 583214
# even_count=0
# odd_count=0
# for i in str(number):
#   if int(i)%2==0:
#     even_count+=1
#   else:
#     odd_count+=1
# print(even_count)
# print(odd_count)

# # Conting Zero :-
# number = 102030405
# count=0
# for i in str(number):
#   if int(i)==0:
#     count+=1
# print(count)


# # Product of values:-
# number = 234
# total=1
# for i in str(number):
#   total*=int(i)
# print(total)

# # REVERSE :-

# num=12345
# reverse=0
# for i in str(num)[::-1]:
#   reverse=reverse*10+int(i)
# print(reverse)

# # Pallindrom
# number=1211
# original=number
# reverse=0
# for i in str(number)[::-1]:
#   reverse=reverse*10+int(i)
# if reverse==original:
#   print("Pallindrom")
# else:
#   print("not Pallindrom")



# # printitng stars pattern :-
# for i in range(1,4):
#   for j in range(1,4):
#     print("*",end=" ")
#   print()

# # printitng stars in new pattern :-
# for i in range(1,5):
#   for i in range(1,i+1):
#     print("*",end="")
#   print()

# # # printitng stars pattern :-
# for i in range(1,5):
#   for j in range(1,6-i):
#     print("*",end=" ")
#   print()

# # # printitng number pattern :-

# for i in range(1,5):
#   for j in range(1,i+1):
#     print(j,end=" ")
#   print()

# # printitng same number pattern :-

# for i in range(1,5):
#   for j in range(1,i+1):
#     print(i,end=" ")
#   print()

# # printitng same number in inverted pattern :-
# for i in range(1,5):
#   for j in range(1,6-i):
#     print(j,end=" ")
#   print()

#       *
#     * *
#   * * *
# * * * *
# # PRINT this Patern:-
# for i in range(1,5):
#   for a in range(1,6-i):
#     print(" ",end=" ")

#   for b in range(1,i+1):
#     print("*",end=" ")
#   print()


# # * * * *
# #   * * *
# #     * *
# #       *
# # Print this pattern:-
# for i in range(1,5):
#   for b in range(1,i+1):
#     print(" ",end=" ")
#   for a in range(1,6-i):
#       print("*",end=" ")
#   print()


#    *
#   ***
#  *****
# *******
#  *****
#   ***
#    *

# # Print this pattern:-

# for i in range(1,5):
#   for j in range(1,5-i):
#     print(" ",end=" ")
#   for k in range(1,2*i):
#     print("*",end=" ")
#   print()

# for a in range(3,0,-1):
#   for c in range(1,5-a):
#       print(" ",end=" ")
#   for b in range(1,2*a):
#     print("*",end=" ")
  
#   print()

# # Count positive and negative numbers from the list
# numbers = [10, -5, 20, -8, 0, 15, -3]
# positiveCounter=0
# negativeCounter=0
# zeroCounter=0
# for i in numbers:
#   if i>0:
#     positiveCounter+=1
#   elif i<0:
#     negativeCounter+=1
#   else:
#     zeroCounter+=1

# print(positiveCounter)
# print(negativeCounter)
# print(zeroCounter)

# # Find duplicate elements in a list :-
# numbers = [10, 20, 30, 20, 40, 10, 50]
# for i in range(len(numbers)):
#   for j in range(len(numbers)):
#     if i<j and numbers[i]==numbers[j]:
#       print(f"{numbers[i]}is duplicate at {j} position.")

# # Count Duplicate elements and Unique Elements in a list :-

# numbers = [10, 20, 30, 20, 40, 10, 50, 20, 10]
# seen=set()
# for i in range(len(numbers)):
#   if numbers[i] not in seen:
#     count=0
#     for j in range(len(numbers)):
#       if  numbers[i]==numbers[j]:
#         count+=1

#     seen.add(numbers[i])
# # for duplicat element
#     if count>1:
#       print(f"{numbers[i]} is {count} times in a list.")
# # for unique element
#     elif count ==1 :
#       print(f"{numbers[i]} is {count} times")

# # Find the frequency of every element in a list.
# numbers = [5, 2, 5, 3, 2, 5, 4, 3, 2]
# seen=set()
# for i in range(len(numbers)):
#   if numbers[i] not in seen:
#     count=0
#     for j in range(len(numbers)):
#       if numbers[i]==numbers[j]:
#         count+=1

#     seen.add(numbers[i])

#     print(f"{numbers[i]} is {count} times.")



# Second Most Frequent Element:-
numbers = [5, 2, 5, 3, 2, 5, 4, 3, 2]
frequency={}
for i in range(len(numbers)):
  if numbers[i] not in frequency:
    count=0
    for j in range(len(numbers)):
      if numbers[i]==numbers[j]:
        count+=1
    frequency[numbers[i]]=count

print(frequency)


largest=0
second_larest=None
for value in frequency.values():
  if value>largest:
    second_larest=largest
    largest=value
  elif second_larest is None or value>second_larest:
    second_larest=value
print(largest)  
print(second_larest)  
# second largest value:-
if second_larest is not None:
  for key,value in frequency.items():
    if value==second_larest:
      print(f"{key} appears {value} times.")
  else :
    print("second largest value does not exist")


    


    