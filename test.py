nb_a_convertir = str(input())

if nb_a_convertir.startswith("0d")  :

        vers_hexa = int(nb_a_convertir[2:])

        res = ''

        while vers_hexa > 0 :
            reste = vers_hexa % 16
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
            vers_hexa = vers_hexa // 2
        
        print(res)