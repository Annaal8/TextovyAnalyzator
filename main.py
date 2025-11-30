import sys

users = ['bob', 'ann', 'mike', 'liz']
passwords = ['123', 'pass123', 'password123', 'pass123']

TEXTS = [
'''Situated about 10 miles west of Kemmerer,
Fossil Butte is a ruggedly impressive
topographic feature that rises sharply
some 1000 feet above Twin Creek Valley
to an elevation of more than 7500 feet
above sea level. The butte is located just
north of US 30 and the Union Pacific Railroad,
which traverse the valley.''',
'''At the base of Fossil Butte are the bright
red, purple, yellow and gray beds of the Wasatch
Formation. Eroded portions of these horizontal
beds slope gradually upward from the valley floor
and steepen abruptly. Overlying them and extending
to the top of the butte are the much steeper
buff-to-white beds of the Green River Formation,
which are about 300 feet thick.''',
'''The monument contains 8198 acres and protects
a portion of the largest deposit of freshwater fish
fossils in the world. The richest fossil fish deposits
are found in multiple limestone layers, which lie some
100 feet below the top of the butte. The fossils
represent several varieties of perch, as well as
other freshwater genera and herring similar to those
in modern oceans. Other fish such as paddlefish,
garpike and stingray are also present.'''
]

username = input("username: ").strip().lower()
user_password = input("password: ").strip()

if username in users:
    index = users.index(username)
    if user_password == passwords[index]:
        print(f"Ahoj, {username}! Přihlášení proběhlo úspěšně.")
        print("Můžeš pokračovat v analýze textu.")
    else:
        print("Špatné heslo. Program bude ukončen.")
        sys.exit()
else:
    print("Nejsi registrovaný uživatel. Program bude ukončen.")
    sys.exit()

print(f"We have {len(TEXTS)} texts to be analyzed.")
print("----------------------------------------")

choice = input(f"Enter a number btw. 1 and {len(TEXTS)} to select: ")
if not choice.isdigit():
    print("Invalid input, terminating the program..")
    sys.exit()

choice = int(choice)
if choice < 1 or choice > len(TEXTS):
    print("Invalid number, terminating the program..")
    sys.exit()

text = TEXTS[choice - 1]
words = text.split()

titlecase = 0
uppercase = 0
lowercase = 0
numbers = 0
sum_numbers = 0
lengths = {}

for word in words:
    word = word.strip(".,!?")
    if word.istitle():
        titlecase += 1
    elif word.isupper() and word.isalpha():
        uppercase += 1
    elif word.islower():
        lowercase += 1
    elif word.isdigit():
        numbers += 1
        sum_numbers += int(word)
    length = len(word)
    if length > 0:
        lengths[length] = lengths.get(length, 0) + 1

print("----------------------------------------")
print(f"There are {len(words)} words in the selected text.")
print(f"There are {titlecase} titlecase words.")
print(f"There are {uppercase} uppercase words.")
print(f"There are {lowercase} lowercase words.")
print(f"There are {numbers} numeric strings.")
print(f"The sum of all the numbers {sum_numbers}")
print("----------------------------------------")

print("LEN| OCCURRENCES |NR.")
print("----------------------------------------")
for length in sorted(lengths):
    stars = "*" * lengths[length]
    print(f"{length:>3}| {stars:<15}|{lengths[length]}")