# FUNCTIONS
"""
A function is aresusable block of code that perform specific task.

Instead of writing the same code again and again , we write it once inside in a function and 
we call whenever we need it.

Reusability
Write once, use many times
"""

# Basic Syntax
"""
def function_name(Name):
    code

EX:-
def greet():
    print("Hello, welcome!")

    
But notice something important: Defining a function does not execute it.

You have to call it:

def greet():
    print("Hello, welcome!")

greet()  it is calling a function.

"""





#Function Definition vs Function Call
 
"""
This is very important.

===>  Function definition

def greet():
    print("Hello")

You are creating the function.

==>  Function call

greet()

You are using/executing the function.

Think:

def greet()
     ↓
Create the machine

greet()
     ↓
Run the machine
"""

# One Rule I Want You to Follow

# For every problem, don't look at the code first.

# Take a notebook and write:
'''
1. What is the input?
2. What is the expected output?
3. What processing is required?
4. Do I need a condition?
5. Do I need a loop?
6. Should I return the result?'''


# # 1)Question 1 — Check Even or Odd

# def even_or_odd(number):
#     if number%2==0:
#         print("\nthe entered number is even")
#     else:
#         print("\nthe entered number is odd")

# even_or_odd(20)

# # user input program

# def even_odd(number):
#     if number%2==0:
#         return "Even"
#     else:
#         return "Odd"

# number=int(input("\nenter the number :"))
# result= even_odd(number)
# print("result= you entered number is  :",result)



# #Question 2 — Calculate Square

# user input

# def cal_square(number):
#     result=number*number
#     return result

# number=int(input("enter a number :"))
# result=cal_square(number)
# print("\nthe square of you entered number is :",result)


# # 
# def square_of_number(number):
#     result=number*number
#     return result
# result=square_of_number(23)
# print(result)


#3) Question 3 — Check Employee Bonus

# def employee_bonus(salary):
#     if salary>=50000:
#         return "employee is eligible for bonus"
#     else:
#         return "employee is not eligible for bonus"
    
# employee_bonus=employee_bonus(560998)
# print(employee_bonus)


# user input

# def salary_bonus(salary):
#     if salary>=50000:
#         return "employee is eligible for bonus"
#     else:
#         return "employee is not eligible for bonus"

# salary=int(input("enter the employee salary :"))
# bonus=salary_bonus(salary)
# print(bonus)


# LEVEL 2

# # 4) Question 4 — Student Pass/Fail

# def pass_fail(marks):
#     if marks>=40:
#         return "the student is pass"
#     else:
#         return "the student is fail"

# marks=int(input("enter the marks :"))
# result=pass_fail(marks)
# print("\nthe marks got for student :",marks)
# print(result)




# #5) Question 5 — Electricity Bill Calculator

# def elecricity_bill(units):
#     if units <=100:
#         return units*5
#     else:
#         return (100*5)+((units-100)*8)

# units=int(input("enter the current units of this month :"))
# total_bill=elecricity_bill(units)

# print("the electric city bill according to your current unit is :",total_bill)




#6) Question 6 — Product Discount

#An e-commerce website gives:

#₹5000 or more → 20%
#₹2000 or more → 10%
#below ₹2000 → 0%

# def product_discount(amount):
#     if amount>=5000:
#         discount= amount*0.20
#     elif amount>=2000:
#         discount= amount*0.10
#     else:
#         discount=0
#     final_price=amount - discount
#     return final_price
    
# amount=int(input("enter the product price:"))
# total_discount=product_discount(amount)
# print("the product amount with lessing of discount :",total_discount)



# LEVEL 3 — Functions + Loops

# Question 7 — Calculate Total Salary

# A company has multiple employee salaries.
# Calculate the total salary.

# def calculate_total_salary(salaries):
#     total=0
#     for salary in salaries:
#         total=total+salary
#     return total

# salaries=list(map(int,input("enter the employees salaries :").split()))
# total_salaries=calculate_total_salary(salaries)
# print("all employees total salary is :",total_salaries)


# salaries2=list(map(int,input("enter the salareis :").split()))
# total_salaries2=calculate_total_salary(salaries2)
# print("the second list employee total salary :",total_salaries2)



# #8) Question 8 — Count how many  Low Attendance 

# def employee_attendence(attendence):
#     count=0
#     for days in attendence:
#         if days<20:
#             count+=1
#     return count
# attendence=list(map(int,input("enter the employees attendence :").split()))
# count_of_attendence=employee_attendence(attendence)
# print(count_of_attendence)

# # second call

# attendence2=list(map(int,input("enter the attendence :").split()))
# count_of_attendence_2=employee_attendence(attendence2)
# print("the total count of attendence less than 20 is :",count_of_attendence_2)



#9) Find Highest Product Price

# def highest_product_price(product_price):
#     highest=product_price[0]

#     for price in product_price:
#         if price>highest:
#             highest=price
#     return highest

# product_price=list(map(int,input("enter the product prices :").split()))
# highest_product_price1=highest_product_price(product_price)
# print(highest_product_price1)




# #10) Find Low-Stock Products


# def low_stock_products(products,stocks):
#     low_stock=[]

#     for product in range(len(products)):
#         if stocks[product]<10:
#             low_stock.append(products[product])
#     return low_stock

# products = input("Enter products: ").split()
# stock = list(map(int, input("Enter stock: ").split()))
# result =low_stock_products(products, stock)
# print("Low stock products:", result)



#11)Find High-Salary Employees

# def higest_salary_of_employees(employees,salary):
#     high_salary_employee=[]

#     for employee in range(len(employees)):
#         if salary[employee]>50000:
#             high_salary_employee.append(employees[employee].title())
            

#     return high_salary_employee

# employees=input("enter the employees names :").split()
# salary=list(map(int,input("enter the employees salary :").split()))

# finding_high_salary_employee=higest_salary_of_employees(employees,salary)
# print("the employee who is getting the higest salary more than 50000 is :",finding_high_salary_employee)




#12) Calculate Average Marks

def calculate_avg_marks(marks):
    total=0

    for mark in range(len(marks)):
        total=total+mark

    average=total/len(marks)
    return average


marks=list(map(int,input("enter the marks :").split()))

result=calculate_avg_marks(marks)
print("the average of all marks :",result)

