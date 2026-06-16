#1 Nested If:- Voting

age = int(input("ENTER your age: "))
is_verify = False
def voting_authentication():
    if age >= 18:
        if is_verify == True:
            print("You are verified")
        else:
            print("You are not verified")
    else:
        print("You can go home, you are underage")

voting_authentication()

#2 for loop

def salary_list():
    salary = [100,200,300,400]
    for i in salary:
        print(i +50)

salary_list()

# while loop

def word_repeater():
    i = 0
    while i < 5:
        print("Amina is a Ke....")
        i += 1

word_repeater()