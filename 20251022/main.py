# Question 1

# option- 1
sentence ="Emma-is-a-data-scientist"
a = sentence.split("-")
for i in a :
    print(i)

# option- 2
sentence ="Emma-is-a-data-scientist"
a = ""

for i in sentence :
    if i != "-":
        a += i
    else :
        print(a)
        a=""
print(a)


# Question 2

# option-1 
str1 = "Python"
reversed_str = str1[::-1]
print(reversed_str)

# option-2 

str1 = "Python"
reversed_str = ""

for char in str1:
    reversed_str = char + reversed_str  

print(reversed_str)

# Question 3

text = "Hello World"
vowels = "aeiouAEIOU"
count = 0

for ch in text:
    if ch.isalpha() and ch not in vowels:
        count += 1

print("Number of consonants:", count)

# Question 4

y = "Python is awesome"
space = y.replace(" ","")
print(space)


# Question 5

password = input("Enter your password: ")

if len(password) >= 8 and ("!" in password or "@" in password or "#" in password or "$" in password or "%" in password or "^" in password or "&" in password or "*" in password):
    print("Password is strong")
else:
    print("Password is not strong")
