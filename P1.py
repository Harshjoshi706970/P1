print('/nWelcomer to the Interactive personal Data  Collector')
name=input('Please enter your Name:')
age=int(input('Please enter your Age:'))
height=float(input('Please enter your height in meters:'))
num=int(input('Please enter your favourite number:'))




print('/nThank you! Here is the information we collected:')
print('Name:',name,('Type:',type(name),'Memory Address:',id(name)))
print('Name:',age,('Type:',type(age),'Memory Address:',id(age)))
print('Name:',height,('Type:',type(height),'Memory Address:',id(height)))
print('Name:',num,('Type:',type(num),'Memory Address:',id(num)))
print('/nYour birth year is approximately:',2025-age,'(based on your age of)',age)
print('Thank you for using the Personal Data Collector.Goodbye')
