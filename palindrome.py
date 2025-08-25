#palindrome
def checkPalindrome(newString):
    low=0
    high=len(newString)-1
    while(low<high):
        if(newString[low]!=newString[high]):
            return False
        low+=1
        high-=1
    return True
s=input()
newString=""
for i in s:
    if(i.isalnum()):
        newString+=i
newString=newString.lower()
print(checkPalindrome(newString))