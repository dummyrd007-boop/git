  #   each stop has a pair (exit,enter).Passengers exit before others enter.strating empty,
  #   print the maximum number of passengers on the bus and the final number.

stops=[(0,5),(2,6),(4,1),(6,0)]
p=0
maxi=0
for i in range(len(stops)):
    p-=stops[i][0]
    
    p+=stops[i][1]
    if p>maxi:
        maxi=p

print(p)
print(maxi)

'''
0 9
'''
#             OR
stops=[(0,5),(2,6),(4,1),(6,0)]
p=0
maxi=0
for exit,enter in stops:
    p-=exit
    
    p+=enter
    if p>maxi:
        maxi=p

print(f"Final :{p}")
print(f"maximum number of passengers:{maxi}")

'''
Final :0
maximum number of passengers:9
'''
