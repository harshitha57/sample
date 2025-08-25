matrix=list(map(int,input().split()))
n=len(matrix)
m=len(matrix[0])
print(n)



'''def isValid(s):
        stack=[]
        for i in s:
            if (i in "({["):
                stack.append(i)
            else:
                if(len(stack)==0):
                     return False
                x=stack.pop()
                if(x=="(" and i==")" or x=="{" and i=="}" or x=="[" and i=="]"):
                            continue
                else:
                     return False
        return len(stack)==0
s=input()
print(isValid(s))'''