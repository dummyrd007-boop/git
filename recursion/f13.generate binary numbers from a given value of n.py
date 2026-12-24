def generatebinary(n,s=""):
    if n==0:
        print(s)
        return
    generatebinary(n-1,s+"0")
    generatebinary(n-1,s+"1")
generatebinary(4)

'''
0000
0001
0010
0011
0100
0101
0110
0111
1000
1001
1010
1011
1100
1101
1110
1111
'''
