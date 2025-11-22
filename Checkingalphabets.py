n=(input("Enter a word:"))
c=(input("Enter the character you want to find:"))
if (len(c)==1):
    print("Sorry you have entered wrong character")
for i in n:
    if (i==c):
        print(c,"Is found")
        break
    else:
        print(c,"Is not found")
        break