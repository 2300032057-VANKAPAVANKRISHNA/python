cgpa = float(input("Enter the cgpa"))
back_log=int(input("Enter the backlogs"))
if cgpa >=7.5:
    if back_log==0:
        print("eligible")
    else:
        print("clear the backlogs")
else:
    print("cgpa is below than required cgpa")
    
