#pseudocode
# START
# N
# for i=1 to N
#   for j=1 to N
#     print(i*j)
# end while
# END

N=int(input())

for i in range (1, N+1):
    for j in range (1, N+1):
        print (f"{i*j:4d}", end=" ")
    print ()
