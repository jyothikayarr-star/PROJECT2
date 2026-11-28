basic = float(input("Enter basic salary: "))
allowances = float(input("Enter allowances: "))
overtime = float(input("Enter overtime amount: "))
incentive = float(input("Enter incentive: "))

gross = basic + allowances + overtime + incentive
deduction = gross * 0.10
net = gross - deduction

print("Gross Salary =", gross)
print("Deduction =", deduction)
print("Net Salary =", net)