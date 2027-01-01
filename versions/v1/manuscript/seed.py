from check import fitted_polynomial
from fractions import Fraction

def predict(r, s, a, b, k):
    if k == 1:
        return 1
    order = {1:3,2:4,3:6}[r*r//(-s)]
    if a == 0 and k % order == 0:
        return 0
    if s != -r*r:
        return None
    if a == 0 and k % 6 in (1, 5):
        return (1 if k % 6 == 1 else -1) * Fraction(r, b)**(k-1)
    if a and b in (0, r*a) and k % 6 == 1:
        return Fraction(1, a**(k-1))
    return None

def main():
    # Ratios of characteristic roots of orders 3, 4 and 6.
    for r, s in [(2,-4), (-3,-9), (2,-2), (-3,-3)]:
        counts = [0,0,0]
        for a in range(-2,3):
            for b in range(-6,7):
                if a == b == 0:
                    continue
                seq = [a,b]
                for i in range(2,12*48+1):
                    seq.append(r*seq[-1]+s*seq[-2])
                for k in range(1,13):
                    c = predict(r,s,a,b,k)
                    even, odd = [fitted_polynomial(seq,k,range(j,49,2)) for j in (0,1)]
                    if c is None:
                        if even is not None and odd is not None and all(abs(x)==abs(y) for x,y in zip(even,odd)):
                            raise ValueError((r,s,a,b,k,even,odd))
                        counts[0]+=1
                    else:
                        if even != [0]*k+[c] or odd != even:
                            raise ValueError((r,s,a,b,k,c,even,odd))
                        counts[1+(c!=0)]+=1
        print(r,s,counts)
if __name__ == '__main__':
    main()
