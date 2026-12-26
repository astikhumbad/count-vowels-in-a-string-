s = input("Enter a string: ")
count = 0

for ch in s.lower():
    if ch in "aeiou":
        count = count + 1

print("Number of vowels:", count)