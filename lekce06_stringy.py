neco = [1, 2, 3, 4, 5]
print (neco[2]) #cislo 
print (neco [1:4]) #slicing - vytvoří nový list, vypíše prvky podle pořadí v []
print (neco [2:3]) #vypise to podobny jako v 1. ale tohle je list !!!

neco.append (10) #vlozi na konec 10
print (neco)
neco = neco + [10, 5] #prodlouzime list 


retezec_znaku = "Ahoj Karle, jak se máš?"#funguje jako seznam
print (retezec_znaku [3])

print (retezec_znaku.split(" "))#rozdeli podle mezer


#dobra vec run debug
zacatek = 0
konec = 0
pole_vysledku=[]

while True:
    for i in range (zacatek, len(retezec_znaku)):
        if retezec_znaku [i] == " ":
            konec = i
            break #break breakuje vždycky nejbližší cyklus

    if i == len (retezec_znaku) -1:#!!!posledni znak se nerovna cilsu delky 
        pole_vysledku.append(retezec_znaku[zacatek:])
        break

    pole_vysledku.append(retezec_znaku[zacatek:konec])

    zacatek = konec + 1 # pricte 1 k tomu kde to zkoncilo aby to slo na dalsi znak
print (pole_vysledku)