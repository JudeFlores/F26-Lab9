from fraction import Fraction

def main():
    f1 = Fraction(3,9)
    print(f1)
    f2 = Fraction(4,10)
    print(f2)
    f3 = f1 + f2
    print(f3)
    f4 = f1 - f2
    print(f4)
    print(f1 == f2)
    print(f1 != f2)
    print(f1 < f2)
    print(f1 <= f2)
    print(f1 > f2)
    print(f1 >= f2)
    print(float(f1))

if __name__ == "__main__":
    main()
