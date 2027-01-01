"""Finite tests for Parts 1 to 3 and the infinite-order obstruction."""
from check import fitted_polynomial
from itertools import product


def main():
    counts = {}
    for (r,s), a, b in product([(4,-4),(-2,-1),(2,-1),(3,-2),(1,1),
                                (3,-1),(-3,2),(2,3),(1,3),(5,2),
                                (1,-1),(-1,-1),(1,-2)],range(-2,3),range(-3,4)):
        if a == b == 0:
            continue
        seq = [a,b]
        for n in range(2,289):
            seq.append(r*seq[-1]+s*seq[-2])
        geometric = a*seq[2] == b*b
        if geometric and abs(a)==abs(b):
            continue
        for k in range(2,9):
            if r*r+4*s < 0 and s == -1:
                x,y,z = seq[::2][:3]
                expected = k%3 != 2 or (x==y)==(x==z)
                pairs = {(seq[n],seq[k*n]) for n in (0,2,4)}
                actual = len(pairs)==len({p for p,t in pairs})
                if actual:
                    from check import interpolate, evaluate
                    polynomial = interpolate(dict(pairs))
                    for n in range(6):
                        sign = (-r)**(n%2)
                        if sign**k*evaluate(polynomial,sign*seq[n])!=seq[k*n]:
                            raise ValueError((r,s,a,b,k,n))
                group = "periodic"
            else:
                expected = (geometric or s in (1-r,1+r) or
                            (r*r+4*s>0 and abs(s)==1 and (2*b==r*a or (a==0 and k%2==1))))
                even,odd = [fitted_polynomial(seq,k,range(i,37,2)) for i in (0,1)]
                actual = even is not None and odd is not None and all(
                    abs(x)==abs(y) for x,y in zip(even,odd))
                group = "unbounded"
            if actual != expected:
                raise ValueError((r,s,a,b,k))
            counts.setdefault(group,[0,0])[int(actual)] += 1
    for group,(no,yes) in counts.items():
        print(f"{group} inputs. {yes} admissible fits and {no} exclusions.")


if __name__ == "__main__":
    main()
