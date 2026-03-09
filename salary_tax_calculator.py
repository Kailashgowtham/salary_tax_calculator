print("===== Salray Tax Calculator =====")
salary=float(input("Enter your yearly salary (₹): "))
if salary<=400000:
    tax_rate = 0
elif salary>400000 and salary<=800000:
    tax_rate = 5
elif salary>800000 and salary<=1200000:
    tax_rate = 10
elif salary>1200000 and salary<=1600000:
    tax_rate = 15
elif salary>1600000 and salary<=2000000:
    tax_rate = 20
else:
    tax_rate = 25

tax_amount = salary * tax_rate / 100
salary_after_tax = salary - tax_amount
monthly_salary = salary_after_tax / 12

print("------------- Tax Report --------------")
print("Yearly Salary            : ₹ ",salary)
print("Tax Rate                 : ₹ ",tax_rate,"%")
print("Tax Amount               : ₹ ",tax_amount)
print("Salary after Tax         : ₹ ",salary_after_tax)
print("Monthly Salary           : ₹  %.2f "%monthly_salary)
print("---------------------------------------")