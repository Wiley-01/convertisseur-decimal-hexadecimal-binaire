import re

#variable pour la bloucle
loop = 0

while loop != 1 :
    
    nb_a_convertir = str(input("Donner un nombre a convertir : "))

    if nb_a_convertir.startswith("0d") or nb_a_convertir.startswith("0b") or nb_a_convertir.startswith("0x") :
        print("\033[3;30mnb de depart :", nb_a_convertir[2:],"\033[0m","\n\033[4;104;30mRésultat des conversion :\033[0m")
    else :
        print("\033[3;30mnb de depart :", nb_a_convertir,"\033[0m","\n\033[4;104;30mRésultat des conversion :\033[0m")

#===============================================
#convertisseur a partir d'un nb binaire :
#===============================================

#vers binaire :
    if nb_a_convertir.startswith("0b") :

        bin_vers_dec = int(nb_a_convertir[2:])

        res = ''

        if bin_vers_dec == 0 :
            print("binaire : ", "\033[1m0b\33[93m0\033[0m")

        else :

            while bin_vers_dec > 0:
                reste = bin_vers_dec % 2
                res = str(reste) + res
                bin_vers_dec = bin_vers_dec // 2

            print("binaire : ", "\33[1m0b\33[93m" + res,"\033[0m")

#vers hexa :
        dec_vers_hexa = int(nb_a_convertir[2:])

        res = ''

        if dec_vers_hexa == 0 :
            print("hexadecimal : ", "\033[1m0x\33[93m0\033[0m")

        else :
            while dec_vers_hexa > 0 :
                reste = dec_vers_hexa % 16
                if reste >= 10 :
                    if reste == 10 :
                        res = "a" + res
                    elif reste == 11 :
                        res = "b" + res
                    elif reste == 12 :
                        res = "c" + res
                    elif reste == 13 :
                        res = "d" + res
                    elif reste == 14 :
                        res = "e" + res
                    elif reste == 15 :
                        res = "f" + res
                else :
                    res = str(reste) + res
                dec_vers_hexa = dec_vers_hexa // 16

            print("hexadecimal : ", "\033[1m0x\33[93m" + res,"\033[0m")

#===============================================
#convertisseur a partir d'un nb hexa :
#===============================================

    elif nb_a_convertir.startswith("0d") :

        dec_vers_bin = int(nb_a_convertir[2:])

        res = ''

        if dec_vers_bin == 0 :
            print("binaire : ", "\033[1m0b\33[93m0\033[0m")

        else :

            while dec_vers_bin > 0:
                reste = dec_vers_bin % 2
                res = str(reste) + res
                dec_vers_bin = dec_vers_bin // 2

            print("binaire : ", "\033[1m0b\33[93m" + res,"\033[0m")

        dec_vers_hexa = int(nb_a_convertir[2:])

        res = ''

        if dec_vers_hexa == 0 :
            print("hexadecimal : ", "\033[1m0x\33[93m0\033[0m")
            continue


        while dec_vers_hexa > 0 :
            reste = dec_vers_hexa % 16
            if reste >= 10 :
                if reste == 10 :
                    res = "a" + res
                elif reste == 11 :
                    res = "b" + res
                elif reste == 12 :
                    res = "c" + res
                elif reste == 13 :
                    res = "d" + res
                elif reste == 14 :
                    res = "e" + res
                elif reste == 15 :
                    res = "f" + res
            else :
                res = str(reste) + res
            dec_vers_hexa = dec_vers_hexa // 16

        print("hexadecimal : ", "\033[1m0x\33[93m" + res,"\033[0m")

#===============================================
#convertisseur a partir d'un nb decimal :
#===============================================

    else :   
        nb_a_convertir = int(nb_a_convertir)

        
        res = ''

#vers binaire
        if nb_a_convertir == 0 :
            print("binaire : ", "\033[1m0b\33[93m0\033[0m")

        else :

            while nb_a_convertir > 0:
                reste = nb_a_convertir % 2
                res = str(reste) + res
                nb_a_convertir = nb_a_convertir // 2

            print("binaire : ", "\033[1m0b\33[93m" + res,"\033[0m")

#vers hexa
        res = ''

        if nb_a_convertir == 0 :
            print("hexadecimal : ", "\033[1m0x\33[93m0\033[0m")
            continue


        while nb_a_convertir > 0 :
            reste = nb_a_convertir % 16
            if reste >= 10 :
                if reste == 10 :
                    res = "a" + res
                elif reste == 11 :
                    res = "b" + res
                elif reste == 12 :
                    res = "c" + res
                elif reste == 13 :
                    res = "d" + res
                elif reste == 14 :
                    res = "e" + res
                elif reste == 15 :
                    res = "f" + res
            else :
                res = str(reste) + res
            nb_a_convertir = nb_a_convertir // 16

        print("hexadecimal : ", "\033[1m0x\33[93m" + res,"\033[0m")