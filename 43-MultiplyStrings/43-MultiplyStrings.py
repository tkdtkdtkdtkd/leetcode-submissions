# Last updated: 12/25/2026, 4:18:09 PM
class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1=='0' or num2=='0': return '0'
        num1,num2=num1[::-1],num2[::-1]
        num3=[0]*(len(num1)+len(num2))
        for i in range(len(num1)):
            for j in range(len(num2)):
                digit=int(num1[i])*int(num2[j])
                num3[i+j]+=digit
                num3[i+j+1]+=(num3[i+j])//10
                num3[i+j]=(num3[i+j])%10
        num3=num3[::-1]
        i=0
        while i<len(num3) and num3[i]==0: i+=1
        res=[str(c) for c in num3[i:]]
        return "".join(res)