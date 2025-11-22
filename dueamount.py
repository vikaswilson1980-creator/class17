bill=int(input("Enter the bill amount:"))
payed=int(input("Enter the amount you payed:"))
dueamount=payed-bill
if (bill==payed):
    pass 
else:
    print("the due amount is",dueamount)