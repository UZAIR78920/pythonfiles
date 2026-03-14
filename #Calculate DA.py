#Calculate DA
def da(basic):
    da=basic*80/100
    return da

#Calculate hra
def hra(basic):
    hra=basic*15/100
    return hra

#Calculate PF
def pf(basic):
    pf=basic*12/100
    
#Income Tax Payable
def itax(gross):
    tax=gross*0.1
    return tax

#Main Program
basic=float(input('Enter basic salary:'))
      
# calculate Gross Salary
gross = basic + da(basic) + hra(basic)
print('Your Gross Salary is : {:10.2f}'.format(gross))

#calculate Net Salary
net=gross-pf(basic)-itax(gross)
print('Your Net Salary is :{:10.2f}'.format(net))

