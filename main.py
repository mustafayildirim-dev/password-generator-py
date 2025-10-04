import random
letters_lc=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
letters_uc=["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]
numbers=["0","1","2","3","4","5","6","7","8","9"]
symbols=["!","#","$","%","&","(",")","*","+"]

print("PASSWORD GENERATOR")
nr_letters_lc=int(input("How many letters in lowercase?: "))
nr_letters_uc=int(input("How many letters in uppercase?: "))
nr_numbers=int(input("How many numbers?: "))
nr_symbols=int(input("How many symbols?: "))

password_list = []
for char in range(0,nr_letters_lc):
    password_list.append(random.choice(letters_lc))
for char in range(0,nr_letters_uc):
    password_list.append(random.choice(letters_uc))
for char in range(0,nr_numbers):
    password_list.append(random.choice(numbers))
for char in range(0,nr_symbols):
    password_list.append(random.choice(symbols))
random.shuffle(password_list)

password=""
for char in password_list:
    password+=char

print(f"Password generated: {password}")