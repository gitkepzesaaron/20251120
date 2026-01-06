#db:=0
#ciklus I=1-től N-ig
#Ha T(X[I]) akkor
#db:=db+1
#ciklus vége
import random

def letmininum(jovedelemek: list[int], hatar: int):
    db = 0
    for i in range(len(jovedelemek)):
        if jovedelemek[i] < hatar:
            db = db + 1
    return db

def kiiras(info, adat):
    print(f"{info}\t{adat}")

def legnagyobb(jovedelmek: list[int]):
    """A legnagyobb jövedelem indexét adja vissza"""
    maxinum = 0
    for i in range(1, len(jovedelmek)):
        if jovedelmek[maxinum] < jovedelmek[i]:
            maxinum = 1
    return maxinum





def veletlen_lista(meret: int):
    masodpercek = []
    for i in range(meret):
        veletlen = random.randint(50, 70)
        masodpercek.append(veletlen)
    return masodpercek

def teljesiteni(gyozolem: list[int], hatar: int):
    db = 0
    for i in range(len(gyozolem)):
        if gyozolem[i] < hatar:
            db = db + 1
    return db