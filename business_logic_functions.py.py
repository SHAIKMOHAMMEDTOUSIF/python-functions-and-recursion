# #1) calculate annual salary

# def calculate_salary(monthly_salary):
#     annual_salary=monthly_salary*12
#     return annual_salary
# monthly_salary=int(input("enter your monthly salary :"))
# annual_salary=calculate_salary(monthly_salary)
# print("\nThe employee total annual salary is :",annual_salary)



# #2) Employee Bonus Eligibility

# def Employee_Bonus_Eligibility(salary):
#     if salary >= 70000:
#         return "employee is eligible for bonus"
#     else:
#         return "employee is not eligible for bonus"

# salary=int(input("enter your salary :"))
# result=Employee_Bonus_Eligibility(salary)
# print("result :",result)


# #3)Employee Performance Rating

# def Employee_Performance_Rating(performance_marks):

#     if performance_marks >= 90:
#         return "Excellent"
#     elif performance_marks >= 75:
#         return "Good"
#     elif performance_marks >= 55:
#         return "Average"
#     elif performance_marks <= 50:
#         return "Poor"
#     else:
#         return "Bad"
#     return
# performance_marks=int(input("enter employee performance marks :"))
# result=Employee_Performance_Rating(performance_marks)
# print("\nthe employee performance rating is :",result)



# #4) . Calculate Total Sales

# def Calculat_Total_Sales(sold):
#     total=0
#     for sale in sold:
#         total=total+sale
#     return total

# sold=list(map(int,input("enter the amount of sales :").split()))
# total_sale=Calculat_Total_Sales(sold)
# print("\n The total sales is :",total_sale)




# #5).Count High-Salary Employees

# def Count_High_Salary_Employees(salaries):

#     count=0
#     for each_salary in salaries:

#         if each_salary >= 70000:
#             count=count+1
#     return count

# salaries=list(map(int,input("enter the salaries :").split()))

# total_high_salary_employees=Count_High_Salary_Employees(salaries)
# print("the total high salary employees are :",total_high_salary_employees)


# def employees_with_high_salary(employees,salaries):
#     list_employees=[]


#     for employee in range(len(employees)):
#         if salaries[employee]>=50000:
#             list_employees.append(employees[employee].title())
#     return list_employees

# employees=input("enter the employee names :").split()
# salaries=list(map(int,input("enter the employee salaries :").split()))
# result=employees_with_high_salary(employees,salaries)
# print("The employees with highest salary",result)


#6) 6. Find Highest Product Price

# def Highest_Product_Price(prices):
#     highest_price=prices[0]
#     for each_price in prices:
#         if each_price > highest_price:
#             highest_price=each_price
#     return highest_price
# prices=list(map(int,input("enter the product prices :").split()))
# the_high_product_price=Highest_Product_Price(prices)
# print("the highest product prices are :",the_high_product_price)



#7) Find Low-Stock Products 

# def low_stock_product(products,stock):
#     low_stock=[]
#     for i in range(len(products)):
#         if stock[i] <= 10:
#             #low_stock.append(stock[i])
#             low_stock.append(products[i])
#     return low_stock


# products=input("enter the products :").split()
# stock=list(map(int,input("enter the stock :").split()))
# result=low_stock_product(products,stock)
# print("the low stock products are :",result)



#8) Employee Salary Analyzer

# def emplooyee_salary_analyzer(names,salaries):
#     highest_salary=[]
#     highest=salaries[0]
#     count=0
#     for i in range(len(names)):

#         if salaries[i] >= 50000:
#             highest_salary.append(names[i])
#             count=count+1

#         if salaries[i]>highest:
#             highest=salaries[i]
#     return highest_salary,highest,count

# names=input("enter the employee names :").split()
# salaries=list(map(int,input("enter the employee salaries :").split()))

# result=emplooyee_salary_analyzer(names,salaries)

# print("High salary employees:", result[0])
# print("Highest salary:", result[1])
# print("Number of high salary employees:", result[2])



"""
result
│
├── [0] → high_salary_employees
│          ['Ravi', 'John', 'Sara']
│
├── [1] → highest
│          90000
│
└── [2] → count
           3

           """


#9) IT Incident Analyzer

def it_incident_analyzer(problem):
    problem=problem.lower()
    detected_problems=[]

    if "vpn" in problem:
        detected_problems.append("VPN")

    if "network" in problem:
        detected_problems.append("Network")

    if "internet" in problem:
        detected_problems.append("Internet")

    if "wifi" in problem:
        detected_problems.append("WiFi")

    if "server" in problem:
        detected_problems.append("Server")

    if "database" in problem:
        detected_problems.append("Database")

    if "password" in problem:
        detected_problems.append("Password")

    problem_count=len(detected_problems)

    return detected_problems,problem_count

problem = input("Describe your IT problem: ")

result = it_incident_analyzer(problem)

print("Detected problems:", result[0])
print("Number of problems:", result[1])