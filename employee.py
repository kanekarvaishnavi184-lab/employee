name=input("Enter employee's name: ")
emp_id=int(input("enter employee's ID: "))
working_days=int(input("total number of working days: "))
attended_days=int(input("number of attended days: "))
if attended_days<=75:
  print("attendance is good.")
else:
   print("low attendance.")
total=attended_days/working_days*100
print("employee's name: ",name)
print("employee's ID: ",emp_id)
print("working days: ",working_days)
print("number of days attended: ",attended_days)
print("employee's attendance: ",total)
print("vaish")
