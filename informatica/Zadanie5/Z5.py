# #https://education.yandex.ru/ege/inf/training/5/task/1?examTaskId=dc689476-3e8e-4da9-b84a-1b8d5ff5e705&examTaskNumber=5&categoryId=2a75d0c9-0d32-4c9c-a819-09787310235b&categoryId=6e250227-f742-4091-806a-4d76b0bed3d9&categoryId=d1779ac5-b1f8-45a0-8b08-399b18c0720c&from=main
# N=115
# def A(N):
    
#     result=''
#     while N>0:
#         result = str(N%8) + result
#         N //=8
#     filtered=''
#     i=0
    
#     while i<len(result):
#         digit = int(result[i])
        
#         if digit %2 !=0:
#             filtered += result[i]
#         i+=1
    
#     otvet=int(filtered,8)
#     return otvet
# print(A(N))


# def system(N):
#     result=''
#     while N>0:
#         result= str(N%4) + result
#         N //=4
#     return 
# print(system(N=2))
    
    
# def N_5(N):
#     N_5=N
#     R_5=''
#     while N_5>0:
#         R_5=str(N_5%5)+R_5
#         N_5 //=5
#     return R_5
    
# def algoritm(N):
#     R_5=N_5(N)
        
#     if N%25==0:
#         R_5=R_5[-3:] + R_5
        
#     else:
#         R_5=R_5 + N_5(N%25)
        
#     R=int(R_5,5)
    
#     return R


# for N in range(1,100000):
#     if algoritm(N)>10000:
#         print(N)
#         break


def preob(N):
    n_2=bin(N)[2:]
    if N%2==0:
        n_2 = '10' + n_2
    else:
        n_2= '1'+n_2+'01'
    return int(n_2,2)
for N in range (1,1000):
    R=preob(N)
    if R<30:
        print(N)