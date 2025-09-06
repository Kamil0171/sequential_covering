import itertools

rekordy = []
with open("dane.txt", "r") as plik:
    linie = [l.strip() for l in plik if l.strip()]

liczba_kolumn = len(linie[0].split())
lista_atrybutow = [f"a{i + 1}" for i in range(liczba_kolumn - 1)]

for linia in linie:
    wartosci = linia.split()
    rekord = {lista_atrybutow[idx]: int(wartosci[idx]) for idx in range(len(lista_atrybutow))}
    rekord["d"] = int(wartosci[-1])
    rekordy.append(rekord)

def czy_sprzeczne(rekord1, rekord2, atrybuty):
    return all(rekord1[atrybut] == rekord2[atrybut] for atrybut in atrybuty) and rekord1["d"] != rekord2["d"]

def generuj_kombinacje_atrybutow(atrybuty, rozmiar_kombinacji):
    return list(itertools.combinations(atrybuty, rozmiar_kombinacji))

znalezione_reguly = []
pokryte_indeksy = []

for rozmiar_reguly in range(1, len(lista_atrybutow) + 1):
    for indeks_obiektu, obecny_rekord in enumerate(rekordy):
        if indeks_obiektu in pokryte_indeksy:
            continue

        kombinacje_atrybutow = generuj_kombinacje_atrybutow(lista_atrybutow, rozmiar_reguly)

        for kombinacja_atrybutow in kombinacje_atrybutow:
            if any(czy_sprzeczne(obecny_rekord, rekordy[j], kombinacja_atrybutow)
                   for j in range(len(rekordy)) if j != indeks_obiektu):
                continue

            pokrywane_rekordy = [j for j in range(len(rekordy))
                                 if all(rekordy[j][atrybut] == obecny_rekord[atrybut]
                                        for atrybut in kombinacja_atrybutow)]

            nowe_pokryte = [j for j in pokrywane_rekordy if j not in pokryte_indeksy]
            pokryte_indeksy.extend(nowe_pokryte)

            warunki_reguly = " ∧ ".join(f"({atrybut}={obecny_rekord[atrybut]})"
                                        for atrybut in kombinacja_atrybutow)
            nowa_regula = (f"o{indeks_obiektu + 1}: {warunki_reguly} "
                           f"⇒ d={obecny_rekord['d']} [{len(pokrywane_rekordy)}]")

            if nowa_regula not in znalezione_reguly:
                znalezione_reguly.append(nowa_regula)
                break

for regula in znalezione_reguly:
    print(regula)