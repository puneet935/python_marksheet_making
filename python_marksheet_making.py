def name():
    return input("Enter Student Name :")
def roll():
    return input("Enter Roll No.     :")
def std():
    return input("Enter Stander      :")
def py():
    return int(input("Enter Python Marks :"))
#print("Python Marks :",py())
def java():
    return int(input("Enter Java Marks   :"))
#print("Java Marks :",java())
def c():
    return int(input("Enter C++ Marks    :"))
#print("C++ Marks :",c())

a=name()
b=roll()
s=std()
x=py()
y=java()
z=c()
print("Enter Stuedtn Name :",a)
print("Enter Roll No.     :",b)
print("Enter Stander      :",s)
print("Python Marks       :",x,"/100")
print("Java Marks         :",y,"/100")
print("C++ Marks          :",z,"/100")


def total(x,y,z):
    total1 = x + y + z 
    return total1

final = total(x,y,z)
print("Total Marks  :",final,"/300")

"""print("Percentage :",final/300*100)
"""

def per():
    percent = final/300
    return percent
print("Percentage   :",per()*100,"%")

per=per()*100

if per>90:
    print("Grade is 'O'")
elif per>70 :
    print("Grade is 'A'")    
elif per>60 :
    print("Grade is 'B'")    
elif per>50 :
    print("Grade is 'C'")
elif per>35 :
    print("Grade is 'D'")
else:
    print("Not Qualified.....!")


