import feladat

jovedelmek = [200000,50000,4000000]

#print(feladat.legnagyobb.__doc__)

#feladat.kiiras(f"Jövedelemek: {jovedelmek}\nA létmininum alatt élők:",feladat.letmininum(jovedelmek, 60000))

#feladat.kiiras(f"Jövedelmek: {jovedelmek}\nLegmagasabb jövedelem helye:",feladat.legnagyobb(jovedelmek)+1)

n = 2
print("2. feladat")
feladat.kiiras(f"{n} db másodperc érték:{feladat.veletlen_lista(n)}\nAki teljesítették:", feladat.teljesiteni(feladat.veletlen_lista(n),60))

