import re

#variable pour la bloucle
loop = 0

while loop != 1 :
    
    nb_a_convertir = str(input("Donner un nombre decimal à convertir : "))

    if nb_a_convertir.startswith("0d") or nb_a_convertir.startswith("0b") or nb_a_convertir.startswith("0x") :
        print("\033[3;30mnb de depart :", nb_a_convertir[2:],"\033[0m","\n\033[4;104;30mRésultat des conversion :\033[0m")
    else :
        print("\033[3;30mnb de depart :", nb_a_convertir,"\033[0m","\n\033[4;104;30mRésultat des conversion :\033[0m")

#===============================================
#convertisseur a partir d'un nb decimal :
#===============================================

    nb_a_convertir = int(nb_a_convertir)

        
    resultat_binaire = ''

#vers binaire

    nb_binaire = nb_a_convertir

    if nb_binaire == 0 :
        print("binaire : ", "\033[1m0b\33[93m0\033[0m")


    else :
        while nb_binaire > 0:
            reste = nb_binaire % 2
            resultat_binaire = str(reste) + resultat_binaire
            nb_binaire = nb_binaire // 2

        print("binaire : ", "\033[1m0b\33[93m" + resultat_binaire,"\033[0m")

#vers hexa
    #variable :
    resultat_hexadecimal = ''
    nb_hexadecimal = str(nb_a_convertir)

    nb_pour_hexadecimal = "0123456789abcdef"

    selection_de_binaire = 4

    if nb_hexadecimal == 0 :
        print("hexadecimal : ", "\033[1m0x\33[93m0\033[0m")
        continue


    while fsf :
        bin_pour_hex = nb_hexadecimal[selection_de_binaire-4:selection_de_binaire]
        
        res = 0
        puissance = 0
    
        while bin_pour_hex > 0:
            chiffre = bin_pour_hex % 10
            res = res + chiffre * (2 ** puissance)
    
            bin_pour_hex = bin_pour_hex // 10
            puissance += 1
        
        selection_de_binaire += 4

    print("hexadecimal : ", "\033[1m0x\33[93m" + resultat_hexadecimal,"\033[0m")