'''age=int(input('Enter a agee: '))
Experience=input('Enter a Experience: ')
Salary=int(input('Enter a salary: '))
if (age>25 and Experience>5 and Salary>50000):
    print('Eligible for promotion')
else:
    print('Not Eligible')'''#1

"""Math=int(input('Enter a marks: '))
Science=int(input('Enter a marks: '))
English=int(input('Enter a marks: '))
if (Math,Science,English>75) and (Math,Science,English>35):
    print('Passed')
elif (Math,Science,English>75):
    print('Distinction')
elif (Math,Science,English>35):
    print('Pass')
else:
    print('Fail')"""#2

"""Username=input('Enter a name: ')
Password=input('Enter a pass: ')
OTP=int(input('Enter a otp: '))
User='siri'
Pass='Kushi@123'
otp=1234
if (Username==User and Password==Pass and OTP==otp):
    print('Login Successfull')
else:
    print('Invalid Credentials')"""#3

"""speed=int(input('Enter a speed: '))
Data_Usage=int(input('Enter a usage: '))
Remaning_Days=int(input('Enter a days: '))
if (speed>100 and Data_Usage>500 and Remaning_Days>20):
    print('Premium Plan')
elif (speed>100 and Data_Usage<500 and Remaning_Days>20):
    print('Standard Plan')
else:
    print('Basic Plan')"""#4

"""degree_avalability=input('Enter a degree: ')
age=int(input('Enter a agee: '))
Experience=input('Enter a Experience: ')
if (age>21 and Experience>=2 and degree_avalability=='yes'):
    print('Eligible for Interview')
else:
    print('Not Eligible')"""#5

"""ticket_availability=input('Enter a ticket: ')
passport_availability=input('Enter a passport: ')
luggage_weight=int(input('Enter a luggage: '))
if (ticket_availability=='yes'and passport_availability=='yes' and luggage_weight<30):
    print('Boarding Allowed')
else:
    print('Boarding Denied')"""#6

"""Marks=int(input('Enter a marks: '))
Attendance=int(input('Enter a attendance: '))
Income=int(input('Enter a income: '))
if(Marks>=85 and Attendance>=90 and Income<300000):
    print('Scholarship Approved')
else:
    print('Scholarship Rejected')"""#7

"""correct_pin=12345
pin=int(input('Enter a pin code: '))
face=input('Enter a face detection status: ')
fingerprint=input('Enter  a fingerprint status: ')
if(pin==correct_pin and face=='yes' and fingerprint=='yes'):
    print('Mobile Unlocked')
else:
    print('Access Denied')"""#8
"""Rooms=int(input('Enter a rooms: '))
Days=int(input('Enter a days: '))
Budget=int(input('Enter a budget: '))
if (Rooms>=2 and Days>=3 and Budget>50000):
    print('Luxury Booking')
elif (Rooms>=2 and Days<3 and Budget>50000):
    print('Standard Booking')
else:
    print('Budget Booking')"""#9

"""Math=int(input('Enter a marks: '))
Science=int(input('Enter a marks: '))
English=int(input('Enter a marks: '))
total=(Math+Science+English)
if (total>=270) and (total>=180):
    print('Topper')
elif (total<270 and total >180):
    print('Average')
else:
    print('Need Improvement')"""#10

"""age=int(input('Enter a agee: '))
weight=int(input('Enter a weight: '))
height=float(input('Enter a height: '))
if (age>18 and weight>50 and height>5.5):
    print('Fitness Category A')
elif (age>18 and weight<50 and height>5.5):
    print('Fitness Category B')
else:
    print('Fitness Category C')"""#11

"""speed=int(input('Enter a speed: '))
Helmet=input('Enter a helmet: ')
license=input('Enter a license: ')
if (speed<80 and license=='yes' and Helmet=='yes'):
    print('No Fine')
elif (speed<80 and license=='no' and Helmet=='yes'):
    print('Heavy Speed')
else:
    print('Normal Speed')"""#12

"""age=int(input('Enter a age: '))
day=input('Enter a day: ')
membership_availability=input('Enter a menbership: ')
if (age<18 and day=='Sunday' and membership_availability=='yes'):
    print('50% Discount')
elif(age<18 and day=='Sunday' and membership_availability=='no'):
    print('25% Discount')
else:
    print('No Discount')"""#13

"""temp=int(input('Enter a temp: '))
wind=int(input('Enter a wind speed: '))
rain=input('Enter a rain status: ')
if(temp>40 and wind>50 and rain=='no'):
    print('Heat Alert')
elif (temp>40 and wind>50 and rain=='yes'):
    print('Storm Alert')
else:
    print('Normal Weather')"""#14

"""purchase=int(input('Enter a amount: '))
cupon=input('Enter a cupon: ')
premium=input('Enter a premium: ')
if (purchase>10000 and cupon=='yes' and premium=='yes'):
    print('Maximum Discount')
elif (purchase>10000 and cupon=='no' and premium=='yes'):
    print('Medium Discount')
else:
    print('No Discount')"""#15

"""id=input('Enter a id card status: ')
fingerprint=input('Enter a fingerprint: ')
access=int(input('Enter a access level: '))
if(id=='yes' and fingerprint=='yes' and access>5):
    print('Access Granted')
else:
    print('Access Restricted')"""#16

"""speed = int(input("Enter speed score: "))
fitness = int(input("Enter fitness score: "))
discipline = int(input("Enter discipline score: "))
if speed > 80 and fitness > 80 and discipline > 80:
    print("Selected")
elif speed > 60 and fitness > 60 and discipline > 60:
    print("Waiting List")
else:
    print("Rejected")"""#17

"""budget = int(input("Enter budget: "))
ram = int(input("Enter RAM size: "))
storage = int(input("Enter storage size: "))
if budget > 100000 and ram >= 16 and storage >= 512:
    print("Gaming Laptop")
elif budget > 50000 and ram >= 8 and storage >= 256:
    print("Office Laptop")
else:
    print("Basic Laptop")"""#18

"""salary = int(input("Enter salary: "))
creditscore = int(input("Enter credit score: "))
experience = int(input("Enter years of experience: "))
if salary > 50000 and creditscore > 750 and experience > 3:
    print("Loan Approved")
elif salary > 30000 and creditscore > 650 and experience >= 1:
    print("Loan Under Review")
else:
    print("Loan Rejected")"""#19

"""door = input("Is door locked? (yes/no): ")
camera = input("Is camera active? (yes/no): ")
alarm = input("Is alarm active? (yes/no): ")
if door == "yes" and camera == "yes" and alarm == "yes":
    print("Home Secure")
else:
    print("Security Warning")"""#20

"""for x in range(10):
    if (x%2)==0:
       print(x**2)"""#1

"""num=5
for i in range(1,11):
    result=num*i
    print(num,"X",i,"=",result)"""#2

"""sum=0
for i in range(1,11):
    sum=sum+i
    print(sum)"""#3

"""word='SIRI'
name=word.lower()
for n in name:
    if n=='a' or n=='e' or n=='i' or n=='o' or n=='u':
        print(n)"""#4

"""num=[1,2,3,4,5]
largest=num[0]
for i in num:
    if i>largest:
      largest=i
print(largest)"""#5

"""word='siri'
name=word.lower()
count=0
for n in name:
    if n=='a' or n=='e' or n=='i' or n=='o' or n=='u':
        count=count+1
       if count==3:
           print('3 Reched')
           break"""#6

"""word='Kushala'
for x in word:
    if x==word.upper():
        continue
    else:
        print(x)"""#7







