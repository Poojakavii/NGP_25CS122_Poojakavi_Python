def Studentinfo(rollno, stname, rank):
    print("rollno :", rollno)
    print("Name :", stname)
    print("Rank :", rank)

Studentinfo(stname='abc', rank=1, rollno='St-1')

def employeeData(empid, empname, salary=30000.00):
    print("Employee ID :", empid)
    print("Employee Name :", empname)

def employeeData(empID, empname, salary=30000.00):
    print("Salary :", salary)

employeeData(empID=1, empname='xyz', salary=40000.00)

def colleg_info(**info):
    print(info)

colleg_info(clg_name="NGP", department="CSE")

def calc():
    return 10 + 20

res1 = calc()  
print(res1)

def bookInfo():
    return "B-1", "complete reference of python", 1500.00

bookid, bookname, price = bookInfo()
print(bookid)
print(bookname)
print(price)