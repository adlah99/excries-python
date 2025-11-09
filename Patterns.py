# for i in range(1,6):
#     for j in range(1,6):
#         print(i,end=" ")

#     print()

# rows = 5
# for i in range(1,rows+1):
#     print(" " * (rows-i) + "*" * (i *2 -1) )


# rows = 5
# for i in range(rows , 0 ,-1):
#     print(" " * (rows-i) + "*" * (i *2 -1) )
"""مثال عل patterns simple"""
# def patterns_5(rows):
#     for i in range(1,rows+1):
#         print(" "*(rows +1 - i) + "* "* (i))
#     print(" "*0 +"* "* (rows+1) )
#     for i in range (rows , 0 ,-1):
#         print(" " * (rows -i +1 ) + "* " * (i))

# n = 9
# patterns_5(n)


# def patterns_5(rows):
#     k = 2*rows-2
#     for i in range(0 , rows):
#         for j in range(0 , k):
#             print(end=" ")
#         k-=1
#         for j in range(0 , i +1):
#             print("*", end=" ")
#         print('\r')
#     k = rows -2
#     # for i in range(rows+1, 0, -1):
#     #     for j in range(0 , k):
#     #         print(end=" ")
#     #     k += 1
#     #     for j in range(0 , i):
#     #         print("*" , end=" ")
#     #     print('\r')
#     for i in range(rows ,-1,-1):
#         for j in range(k , 0 ,-1):
#             print(end=" ")
#         k +=1
#         for i in range(0,i+1):
#             print("*", end=" ")
#         print('\r')

# n=5
# patterns_5(n)

""" مثال اخر على patterns code"""
# def patterns_4(rows):
#     k =rows -2
#     for i in range(rows , -1, -1):
#         for j in range( k , 0 , -1):
#             print(end=" ")
#         k+=1
#         for j in range(0 , i+1):
#             print("*", end=" ")
#         print('\r')
#     k = 2*rows - 2
#     for i in range(0, rows+1):
#         for j in range(0, k):
#             print(end=" ")
#         k-=1
#         for j in range(0,i+1):
#             print("*", end=" ")
#         print('\r')

# n = 5
# patterns_4(n)

"""مثال اخر """
# for i in range(0,6,2)
#     print("*")

# def patterns_3():
#     size =15
#     for a in range(int(size/2), size+1,2):
#         for b in range(1 , size-a,2 ):
#             print(" ", end="")
#         for b in range(1, a+1):
#             print("A",end="")
#         for b in range(1 , (size-a)+1 ):
#             print(" " , end="")
#         for b in range(1 , a):
#             print("A",end="")
#         print('\r')
#     for b in range(size , -1 ,-1):
#         for a in range(b,size):
#             print(" ", end="")
#         for a in range(1 , b*2):
#             print("B",end="")
#         print('\r')

# patterns_3() 

# rows = 6
# for i in range(1,rows):
#     for j in range(i):
#         print(i , end=" ")
#     print('')

# rows = 6
# b = 5
# for i in range(1, rows):#for i in range(rows,1,-1) b=0 b+=1 print(b)
#     for j in range(b):
#         print(i , end=" ")
#     print('')#print('\r')
#     b-=1
# size = 7
# for i in range(size * size):
#     row = i//size
#     col = i %size
#     if row == col or row + col == size - 1:
#         print("*", end="")
#     else:
#         print(" ", end="")
#     if col == size - 1:
#         print()
 
# size = 7
# for i in range(size*size):
#     row = i//size
#     col = i %size
#     if row == 0 or row == size -1 or col+row ==size -1:
#         print("*",end="")
#     else:
#         print(" ",end="")
#     if col == size -1:
#         print("")

# size =5
# for i in range(1,size):
#     for j in range(1,i+1):
#         print(j,end=" ")
#         if j == i:
#             print()
    # size +=2