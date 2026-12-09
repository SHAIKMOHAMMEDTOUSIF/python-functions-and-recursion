# #1) countdown

# def countdown(number):
#     if number==0:
#         return
#     print(number)

#     countdown(number-1)
# number=int(input("enter the number :"))
# countdown(number)
# (or)
# result=countdown(number)
# print(result)




#2)Recursive sum

# def recursive_sum(number):

#     if number==0:
#         return 0
#     return number + recursive_sum(number-1)
        


# number=int(input("enter a number :"))
# result=recursive_sum(number)
# print("sum",result)


#3) recursive factorial

def recursive_factorial(number):
    if number==1:
        return 1
    return number*recursive_factorial(number-1)

number=int(input("enter a number :"))
fact_of_number=recursive_factorial(number)
print(fact_of_number)
