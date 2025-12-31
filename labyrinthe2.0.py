import sys
sys.stdin=open("input4.txt","r")
""" salut les gars le principe du ce programme est le suivant:
- initialement le labyrinthe est defii par l'utilsateur ceci a travers le fait que chaque case du labyrinthe est affecte d'une valeur de verite definissant aisi si ce dernier contient un mur ou pas
-ensuite le programme se place sur la case initiale verifie si il peut effectuer un deplacement tout au tour de lui en fonction bien sur de la presence ou non d'un mur mais comment ca se passe
* durant chacune de ces instructions il est important de savoir dans quelle zone du labyrinthe lìon se trouve pour determiner le nombres de deplacement faisables sans murs puis de definir definitivement ces deplacement  la a lìaide des murs presents dans les cases
*une fois une possibilite de deplacement trouvee l'on se deplace et gerde en memoire le deplacement il est a noter que tous les deplacemtns possibles etant dans une case seront detectes et enregistres
*une fois etant dasn une case cette dernier fais desormais partie de la liste noire cad qu'elle est consideree comme une case comportant un mur pour eviter les redondances afin d'avoir un meilleure complexite
*les deplacement se font preogrwssivement jusqu'a ce que l'ona arrive sur la case finale et a ce moment on arrete le processu de deplacemetn et renvoie le chemin le plus court ayant conduit au resultat
*le labyrinthe final assigne du dit chemin est donne et le programme prend fin
"""
"""DEFINITION DES DIFFERENTES FONCTIONS"""
"""FONCTION PERMETTANT DE DEFINIR LE LABYRINTHE"""
def def_labyrinthe():
    a = "Veillez configurer le labirinthe en mettant oui ou non les murs dans les cases le mur est represente par 0 et 1 represente l'absence du mur"
    n = int(input("enetez le nombre de case par ligne"))
    caseaf = ["\033[42m  \033[0m"]
    case = [7]
    for i in range(2, n * n):
        sta = input("entez l'element nemero {0}".format(i))
        if sta == "0":
            caseaf.append("\033[40m  \033[0m")
            case.append(0)
        else:
            caseaf.append("\033[44m  \033[0m")
            case.append(7)
    caseaf.append("\033[42m  \033[0m")
    case.append(7)
    vale = int(input())
    return caseaf,case,n,vale
"""FONCTION QUI PERMET D'AFFICHER LE LABYRINTHE"""
def aff_laby(caseaf,n):
    print("VOICI LE LABIRINTHE")
    for i in range(0, n):
        for j in range(0, n):
            print(caseaf[j + n * i], end="")
        print("")
"""FONCCTION QUI PERMET DE DETERMINER LA ZONE D'UNE CASE D'INDICE QUELCONQUE"""
def position(i,n):
    pos=0
    if i<n:
        pos=1
    elif i>n*n-n-1:
        pos=2
    else:
        k=0
        v=0
        while k<n and v==0:
            if i==k*n:
                v=1
            k+=1
        if v==1:
            pos=3
        else:
            k=1
            v=0
            while k<n+1 and v==0:
                if i==k*n-1:
                    v=1
                k+=1
            if v==1:
                pos=4
            else:
                pos=5
    return pos
"""FONCTION QUI EFFECTUE LES DEPLACEMENTS ETANT SUR UNE CASE PRECISE"""
def depla(pos,pos1,chemin,case1,dict,a):
    b=[]
    var=0
    te=len(a)+1
    dep1,dep2,dep3,dep4=val(dict, pos, n, te, pos1)
    if pos != 0 and pos != n - 1 and pos != n * n - n :
        if pos1 == 1 :
            if int(case1[pos + 1]) == 1 and dep1==1 :
                b = a.copy()
                b.append(pos + 1)
                chemin.append(b)
                dict[pos+1]=len(b)
                var=1
                b=[]
            if int(case1[pos - 1]) == 1 and dep2==1:
                b = a.copy()
                b.append(pos - 1)
                chemin.append(b)
                dict[pos -1] = len(b)
                b = []
                var = 1
            if int(case1[pos + n]) == 1 and dep3==1:
                b = a.copy()
                b.append(pos + n)
                chemin.append(b)
                dict[pos + n] = len(b)
                b = []
                var = 1
        elif pos1 == 2:
            if int(case1[pos + 1]) == 1 and dep1==1:
                b = a.copy()
                b.append(pos + 1)
                chemin.append(b)
                dict[pos + 1] = len(b)
                b = []
                var = 1

            if int(case1[pos - 1]) == 1 and dep2==1 :
                b = a.copy()
                b.append(pos - 1)
                chemin.append(b)
                dict[pos -1] = len(b)
                b = []
                var = 1
            if int(case1[pos - n]) == 1 and dep4==1:
                b = a.copy()
                b.append(pos - n)
                chemin.append(b)
                dict[pos -n] = len(b)
                b = []
                var = 1
        elif pos1 == 3:
            if int(case1[pos + 1]) == 1 and dep1==1:
                b = a.copy()
                b.append(pos + 1)
                chemin.append(b)
                dict[pos + 1] = len(b)
                b = []
                var = 1
            if int(case1[pos + n]) == 1 and dep3==1:
                b = a.copy()
                b.append(pos + n)
                chemin.append(b)
                dict[pos + n] = len(b)
                b = []
                var = 1
            if int(case1[pos - n]) == 1 and dep4==1:
                b = a.copy()
                b.append(pos - n)
                chemin.append(b)
                dict[pos -n] = len(b)
                b = []
                var = 1
        elif pos1 == 4:
            if int(case1[pos + n]) == 1 and dep3==1:
                b = a.copy()
                b.append(pos + n)
                chemin.append(b)
                dict[pos + n] = len(b)
                b = []
                var = 1
            if int(case1[pos - 1]) == 1 and dep2==1:
                b = a.copy()
                b.append(pos - 1)
                chemin.append(b)
                dict[pos -1] = len(b)
                b = []
                var = 1
            if int(case1[pos - n]) == 1 and dep4==1 :
                b = a.copy()
                b.append(pos - n)
                chemin.append(b)
                dict[pos -n] = len(b)
                b = []
                var = 1
        elif pos1 == 5:
            if int(case1[pos + 1]) == 1 and dep1==1 :
                b = a.copy()
                b.append(pos + 1)
                chemin.append(b)
                dict[pos + 1] = len(b)
                b = []
                var = 1
            if int(case1[pos - 1]) == 1 and dep2==1:
                b = a.copy()
                b.append(pos - 1)
                chemin.append(b)
                dict[pos - 1] = len(b)
                b = []
                var = 1
            if int(case1[pos - n]) == 1 and dep4==1 :
                b = a.copy()
                b.append(pos - n)
                chemin.append(b)
                dict[pos -n] = len(b)
                b = []
                var = 1
            if int(case1[pos + n]) == 1 and dep3==1 :
                b = a.copy()
                b.append(pos + n)
                chemin.append(b)
                dict[pos + n] = len(b)
                b = []
                var = 1
    elif pos == 0:
        if int(case1[pos + 1]) == 1 and dep1==1:
            b = a.copy()
            b.append(pos + 1)
            chemin.append(b)
            dict[pos + 1] = len(b)
            b = []
            var = 1
        if int(case1[pos + n]) == 1 and dep3==1:
            b = a.copy()
            b.append(pos + n)
            chemin.append(b)
            dict[pos + n] = len(b)
            b = []
            var = 1
    elif pos == n - 1:
        if int(case1[pos - 1]) == 1 and dep2==1:
            b = a.copy()
            b.append(pos - 1)
            chemin.append(b)
            dict[pos - 1] = len(b)
            b = []
            var = 1
        if int(case1[pos + n]) == 1 and dep3==1:
            b = a.copy()
            b.append(pos + n)
            chemin.append(b)
            dict[pos + n] = len(b)
            b = []
            var =1
    elif pos == n * n - n:
        if int(case1[pos + 1]) == 1 and dep1==1:
            b = a.copy()
            b.append(pos + 1)
            chemin.append(b)
            dict[pos + 1] = len(b)
            b = []
            var = 1
        if int(case1[pos - n]) == 1 and dep4==1:
            b = a.copy()
            b.append(pos - n)
            chemin.append(b)
            dict[pos -n] = len(b)
            b = []
            var = 1
    return chemin,var,case1
"""FONCTION QUI VERIFIE SI UNE CASE EST ACCESSIBLE """
def val(dict,pos,n,te,posit):
    pos1=1
    pos2=1
    pos3=1
    pos4=1
    if pos != 0 and pos != n - 1 and pos != n * n - n :
        if posit == 1:
            pos4=0
            if pos+1 in dict :
                if dict[pos+1]<te:
                    pos1=0
            if pos-1 in dict:
                if dict[pos-1]<te:
                    pos2=0
            if pos+n in dict  :
                if dict[pos+n]<te:
                    pos3=0
        elif posit ==2:
            pos3=0
            if pos+1 in dict :
                if dict[pos+1]<te:
                    pos1=0
            if pos-1 in dict:
                if dict[pos-1]<te:
                    pos2=0
            if pos-n in dict  :
                if dict[pos-n]<te:
                    pos4=0
        elif posit == 3:
            pos2=0
            if pos+1 in dict :
                if dict[pos+1]<te:
                    pos1=0
            if pos+n in dict:
                if dict[pos+n]<te:
                    pos3=0
            if pos-n in dict  :
                if dict[pos-n]<te:
                    pos4=0
        elif posit == 4:
            pos1=0
            if pos-1 in dict :
                if dict[pos-1]<te:
                    pos2=0
            if pos+n in dict:
                if dict[pos+n]<te:
                    pos3=0
            if pos-n in dict  :
                if dict[pos-n]<te:
                    pos4=0
        elif posit == 5:
            if pos+1 in dict :
                if dict[pos+1]<te:
                    pos1=0
            if pos-1 in dict:
                if dict[pos-1]<te:
                    pos2=0
            if pos+n in dict  :
                if dict[pos+n]<te:
                    pos3=0
            if pos-n in dict  :
                if dict[pos-n]<te:
                    pos4=0
    elif pos == 0:
        pos2=0
        pos4=0
        if pos + 1 in dict:
            if dict[pos + 1] < te:
                pos1 = 0
        if pos + n in dict:
            if dict[pos + n] < te:
                pos3 = 0
    elif pos == n - 1:
        pos1=0
        pos4=0
        if pos + n in dict:
            if dict[pos + n] < te:
                pos3 = 0
        if pos - 1 in dict:
            if dict[pos - 1] < te:
                pos2 = 0
    elif pos == n * n - n:
        pos2=0
        pos3=0
        if pos + 1 in dict:
            if dict[pos + 1] < te:
                pos1 = 0
        if pos - n in dict:
            if dict[pos - n] < te:
                pos4 = 0
    return pos1,pos2,pos3,pos4
"""FONCTION QUI AFFICHE LE LABYRINTHE ASSIGNE DU OU DES CHEMINS LES PLUS COURTS"""
def aff1_laby(chemin,n):
    gt=len(chemin)
    a=0
    bon=1
    while a<gt and bon==1:
        try :
            f = chemin[a]
            h = len(f)
            g = f[h - 1]
            if g != n * n - 1 or h > len(chemin[0]):
                del chemin[a]
                a-=1
        except:
            bon=0
        a+=1
    g=len(chemin)
    m=0
    bon=0
    while m<g:
        print("VOICI LE CHEMIN ",m+1)
        for i in range(0, n):
            for j in range(0, n):
                l=0
                while l<len(chemin[m]):
                    if j + n * i == chemin[m][l]:
                        bon = 1
                    l+=1
                if bon == 0:
                    print(caseaf[j + n * i], end="")
                else:
                    print("\033[48;5;214m  \033[0m", end="")
                    bon = 0
            print("")
        m+=1
    print(chemin)
ch1=[0]
ch2=[0]
ch3=[0]
ch4=[0]
ta1=1
ta2=1
ta3=1
ta4=1
caseaf,case,n,vale =def_labyrinthe()
aff_laby(caseaf,n)
chemin=[[0]]
case1 = case.copy()
a=chemin[0]
b =[]
pos=0
dict={0:0}
var=0
if int(case1[1]) == 1:
    b = a.copy()
    b.append(1)
    chemin.append(b)
    dict[ 1] = len(b)
    b = []
    var = 1
if int(case1[n]) == 1 :
    b = a.copy()
    b.append(n)
    chemin.append(b)
    dict[ n] = len(b)
    b = []
    var = 1
com=1
de=0
exp=1
cos=1
if var==0:
    print("ce labyrinthe n'a pas de solutions du moins dans les ensembles dont nous disposont actuellement dans le monde de la logique il n'y a pas de solutions")
else:
    del chemin[0]
    a = chemin[0]
    tai = len(a)
    pos = a[tai - 1]
    while pos!= n*n-1 and de!=exp:
        if pos==105:
            psa=1
        case1[n*n-1]=1
        chemin, var, case1 = depla(pos, position(pos, n), chemin, case1,dict, a)
        try:
            a=chemin[cos]
            be = chemin[1]
        except IndexError:
            a = chemin[0]
            be = chemin[1]
        fg=len(chemin)
        cos=1
        tai=len(a)
        pos=a[tai-1]

        t=len(be)
        try:
            ch1 = chemin[fg- 1]
            ta1=len(ch1)
        except IndexError:
            pass
        try:
            ch2 = chemin[fg- 2]
            ta2=len(ch2)
        except IndexError:
            pass
        try:
            ch3 = chemin[fg - 3]
            ta3=len(ch3)
        except IndexError:
            pass
        try:
            ch4 = chemin[fg - 4]
            ta4=len(ch4)
        except IndexError:
            pass
        if vale==2:

            if ch1[ta1-1] == n*n-1 or ch2[ta2-1]==n*n-1 or ch3[ta3-1]==n*n-1 or ch4[ta4-1]==n*n-1 :
                pos=n*n-1
        if be[t-1]!= n*n-1:
            del chemin[0]
        else:
            chemin.append(chemin[0])
            del chemin[0]
            if com == 1:
                exp = len(chemin) - 1
                com = 0
        if com==0:
            de+=1
        if len(chemin)==0:
            pos=n*n-1
            print("ce labyrinthe n'a pas de solutions du moins dans les ensembles dont nous disposont actuellement dans le monde de la logique il n'y a pas de solutions")
print(chemin)
aff1_laby(chemin,n)
