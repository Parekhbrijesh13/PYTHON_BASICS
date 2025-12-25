from employee import *

basic = float(input("Enter the basic salary: "))
gross = basic + da(basic) + hra(basic)

print("Your Gross Salary is : {:10.2f}".format(gross))

net = gross - pf(basic) - itax(gross)

print("Your Net Salary is   : {:10.2f}".format(net))
