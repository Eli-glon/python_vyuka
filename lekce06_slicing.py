moje_policko = [1,2,3,4,5,6,7,8,9,10]

print (moje_policko [0:3] )# <0,3)
print (12*"*")

#vypise prvni 2 cisla, druhy 2 cislo 1,2 2,3
for i in range (len(moje_policko)-1):#na konci by uz 10 nemela dvojici - musim koncit driv (jakoby slicingu to je jedno ale nam neni)
    print(moje_policko[i:i+2])# [0,2] [1,3] [2,4] - pozor prvni znak je nulty znak 

print(12 * "*")
# 1,2 3,4 5,6 - bez opakovani
for i in range (0, len(moje_policko) - 1, 2): #[0,2] [2,4]¨
    print(moje_policko[i:i+2])

#zpusob 2
for i in range (0, len(moje_policko)//2):#[2*i, 2+2i], musime delat celociselny dělení beo prevedeni na int -> range bere jen int a pri klasickym deleni neni zaruceny cely cislo
    print(moje_policko[2*i:2*i + 2])#je dobry psat si kontrolni vypisy 

print(13*"*")

#trojice a sečetli 3 cisla v trojici (tady budou 3)
for i in range (len(moje_policko)//3):
    print (moje_policko[3 * i:3*i+3])
    soucet = moje_policko [3 * i] + moje_policko [3*i+1 ] + moje_policko [3 * i + 2] # ruco struco vypisu jednotlive znaky v listu a sectu je 
    print(soucet)


#napsat soucet trojic do listu
soucet_list = []
for i in range (len(moje_policko)//3):
    print (moje_policko[3 * i:3*i+3])
    soucet = moje_policko [3 * i] + moje_policko [3*i+1 ] + moje_policko [3 * i + 2]
    soucet_list.append(soucet)
print (soucet_list)


print (moje_policko[:5]) #pouziju
print (moje_policko[5:])#doplni si limit # asi pouziju
print (moje_policko[:])#od zacatku do konce # syntakticka blbost
print (moje_policko [:5:2])#od zacatku do 5 po 2
print (moje_policko[:5:-2])
print (moje_policko[::-1])#otocim pole ->realne pouziva



soucet = 0
for i in range(len(moje_policko)):
    soucet=soucet+moje_policko[i]

soucet=0
for cislo in moje_policko:
    soucet=soucet+cislo


sum(moje_policko)