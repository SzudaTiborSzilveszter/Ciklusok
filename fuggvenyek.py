import math

def kiiras():
    cv=1
    while (cv<=10):
        if(cv==9):
            print(cv, end=" ")
        else:
            print(cv, end=", ")
        cv+=2
    print("\nItt a ciklus vége")

def visszairas():
    cv=10
    while (cv>=-2):
        if (cv==-2):
            print(cv, end=" ")
        else:
            print(cv, end=", ")
        cv-=1
    print("\nItt a ciklus vége")

def tizenhatszam(a:int, b:int):
    cv=a
    while (cv<=b):
        if(cv==b):
            print(cv,end=" ")
        else:
            print(cv,end=", ")
        cv+=1
    print("\nItt a ciklus vége")

def paros():
    cv=1
    while(cv<=10):
        if(cv%2==0):
            print(cv, end=", ")
        cv+=1
    print("\nItt a ciklus vége")

def negyzet():
    cv=1
    while(cv<=10):
        if(math.sqrt(cv).is_integer()):
            print(cv, end=", ")
        cv+=1
    print("\nItt a ciklus vége")

def bekeres():
    cv=int(input("Adjon meg egy egész számot: "))
    i=1
    while i <= cv:
        if cv%i==0:
            print(i, end=" ")
        i+=1
    print("\nItt a ciklus vége")

def prime():
    n = int(input("Adj meg egy egész számot: "))
    i = 2
    is_prime = True
    while i <= n ** 0.5:
        if n % i == 0:
            is_prime = False
        i += 1
    if n <= 1:
        is_prime = False
    if is_prime:
        print(f"{n} prím szám.")
    else:
        print(f"{n} nem prím szám.")

def kis_prime():
    n = int(input("Adj meg egy egész számot: "))
    num = 2
    while num < n:
        is_prime = True
        i = 2
        while i <= num ** 0.5:
            if num % i == 0:
                is_prime = False
            i += 1
        if is_prime:
            print(num, end=", ")
        num += 1
    print("\nItt a ciklus vége")

    