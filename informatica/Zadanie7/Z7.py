# A=8000*6000*18
# A=A/8/1024

# B=320*240*7
# B=B/8/1024

# otvet=((A-B)*1348897)//(1024**2)
# print(otvet)

# count=0
# i=int(82310625)
# while i:
#     if i<2:
#         break
#     else:
#         i=i/2
#         count+=1
# print(count)
# print(2**count)



# pic=12441600 #вес фото в байт
# ram=38*(1024**3) #хранилище в байтах
# map_ram=ram//pic #сколько фото вмещается в карту памяти
# pak_pic=63792 #количество фото за всё время
# m=pak_pic*map_ram  #умножаю кол. фото на кол. фото вмещается в памяти
# map=pak_pic//map_ram #количиство фото в карте
# print(map*map_ram) #количество фотографии на 19 картах
# #>>>62301


# a=(2*66000*32)
# b=(2*44000*16)
# print(a/b*66)



# D=56000
# B=15
# t=(27*60+27)/28
# A=D*B*t*2 #вес одного трека без заголовками бит
# A=A*28 #вес всего альбома без заголовками бит
# #--------------------
# down=367217732
# time=332
# alibom=down*time #вес альбока с заголовками
# otvet=alibom-A
# print(otvet)
# otvet=otvet/(8*1024*28)
# print(otvet)


# screen=2560*1440
# pack=200*screen
# limit=1024**3*8
# net=pack/screen
# print(net)