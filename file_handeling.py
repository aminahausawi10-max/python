file=open("today.py", "a")
file.write("hello world")
print(file.name)
file.close()

file=open(today.py,"a")
file.write("\nhey, this is line 2'")
print(file.name)
file.close()

file=open("today.py","a")
file.write("\nhey, this is line 3")
print(file.name)
file.close()

with open("today.py","r") as file:
 print(file.read())

 try:
  num1=int(input("enter a number"))
  print(10 / num1)

 except:
  print("num1 is not an integer value")

  try:
   num1=ini(input("enter number"))
   print(10 // num1)
  except ValueError:
   print("num1 is not an integer value")
  except ZeroDivisionError:
   print("cannot be divided by zero")

   try:
    file=open("tiday.py","r")
    print(file.read())
   except FileNotFoundError:
    print("not exist")

    with open("today.py","r") as file:
     for line in file:
      print(lne)


