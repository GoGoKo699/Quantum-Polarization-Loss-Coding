"""Reproducible certified finite comparison for the three-carrier logical channel.

Needs Python >= 3.10 and SymPy. Coherent information (CI) is per logical block.
Two independent logical channel uses mean SIX physical carrier uses, with the
unknown common optical axes allowed to change between each group of three.

All coefficients and candidate states are exact rational/algebraic. Matrix
characteristic polynomials are obtained in Q(i sqrt(3)) with exact arithmetic.
SymPy isolates each real eigenvalue in rational intervals. Elementary entropy
evaluation uses outward-rounded Decimal interval arithmetic. Monotonicity of
G(t) establishes a full continuum upper bound, not a sampled maximum.
"""
import math
from fractions import Fraction as F
from decimal import Decimal as D, Context, ROUND_FLOOR, ROUND_CEILING
from itertools import product
import sympy as sp

# Q(i sqrt(3)) with pair a,b representing a+b*i*sqrt(3)
class Alg:
    def __init__(self,a=0,b=0):
        if isinstance(a,Alg):self.a,self.b=a.a,a.b
        else:self.a,self.b=F(a),F(b)
    def __add__(self,o):
        o=Alg(o);return Alg(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):return Alg(-self.a,-self.b)
    def __sub__(self,o):return self+-Alg(o)
    def __rsub__(self,o):return Alg(o)+-self
    def __mul__(self,o):
        o=Alg(o);return Alg(self.a*o.a-3*self.b*o.b,self.a*o.b+self.b*o.a)
    __rmul__=__mul__
    def __truediv__(self,n):return Alg(self.a/F(n),self.b/F(n))
    def conj(self):return Alg(self.a,-self.b)
    def rational(self):
        assert self.b==0
        return self.a

def arr(a):return [[Alg(x) for x in row] for row in a]
def eye(n):return arr([[int(i==j) for j in range(n)] for i in range(n)])
def scale(s,A):return [[s*x for x in row] for row in A]
def mul(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def sub(A,B):return [[x-y for x,y in zip(r,s)] for r,s in zip(A,B)]
def kron(A,B):
    return [[A[i//len(B)][j//len(B[0])]*B[i%len(B)][j%len(B[0])] for j in range(len(A[0])*len(B[0]))] for i in range(len(A)*len(B))]
def tr(A):return sum(A[i][i] for i in range(len(A)))

# interval arithmetic, context floor / ceiling, transcendental functions
# Decimal ln/sqrt are correctly rounded (ROUND_HALF_EVEN), so next adjacent
# numbers provide strict outward endpoint bounds regardless of that mode.
lo=Context(prec=60,rounding=ROUND_FLOOR)
hi=Context(prec=60,rounding=ROUND_CEILING)
mid=Context(prec=60)
class Iv:
    def __init__(self,x=0,y=None):
        if isinstance(x,Iv):
            self.l,self.h=x.l,x.h
        elif y is None:
            x=F(x);self.l=lo.divide(D(x.numerator),D(x.denominator));self.h=hi.divide(D(x.numerator),D(x.denominator))
        else:
            self.l,self.h=x,y
        assert self.l<=self.h
    def __add__(self,o):
        o=Iv(o);return Iv(lo.add(self.l,o.l),hi.add(self.h,o.h))
    __radd__=__add__
    def __neg__(self):return Iv(self.h.copy_negate(),self.l.copy_negate())
    def __sub__(self,o):return self+-Iv(o)
    def __rsub__(self,o):return Iv(o)+-self
    def __mul__(self,o):
        o=Iv(o);return Iv(min(lo.multiply(a,b) for a,b in product((self.l,self.h),(o.l,o.h))),max(hi.multiply(a,b) for a,b in product((self.l,self.h),(o.l,o.h))))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=Iv(o)
        assert o.l>0 or o.h<0
        return self*Iv(lo.divide(D(1),o.h),hi.divide(D(1),o.l))
    def sqrt(self):
        assert self.l>=0
        L=mid.sqrt(self.l)
        H=mid.sqrt(self.h)
        return Iv(D(0) if L==0 else lo.next_minus(L),hi.next_plus(H))
    def ln(self):
        assert self.l>0
        return Iv(lo.next_minus(mid.ln(self.l)),hi.next_plus(mid.ln(self.h)))
    def __str__(self): return f'[{self.l},{self.h}]'

ln2=Iv(2).ln()
def sent(x):
    if x.l==x.h==0:return Iv()
    assert x.l>0
    return -(x*x.ln())/ln2
def G(t):
    t=F(t)
    if t==0:return Iv()
    if t==1:return Iv(1)
    q=Iv(t)/(2*(1+Iv(1-t).sqrt()))
    return sent(q)+sent(1-q)

def params(x,y):
    a,b=1-x,1-y
    return x*y*(x+y)/2,a*b*(a+b)/2,a*b*(x+y)/2,x*y*(a+b)/2,(x-y)**2/3

def exact_effects(x,y):
    p,e,u,v,d=params(x,y)
    # original P_i are planar; in the logical Y eigenbasis these are equatorial.
    I=eye(2);omega=Alg(-F(1,2),F(1,2))
    zs=[Alg(1),omega,omega*omega]
    P=[arr([[F(1,2),z/F(2)],[z.conj()/F(2),F(1,2)]]) for z in zs]
    effects=[("B",scale(p,I)),("E",scale(e,I))]
    for Pi in P:
        Qi=sub(I,Pi);Mi=sub(scale(u+d,I),scale(d,Pi))
        effects += [("E",Mi),("C",scale(v,Pi)),("C",scale(v+d,Qi))]
    for a,b in product(range(2),repeat=2):
        assert sum(E[a][b] for _,E in effects).rational()==F(a==b)
    return effects

def exact_input(t):
    # (1-t)^2 |00><00| + 2t(1-t)|W><W| + t^2 |11><11|
    # where |0>=|+Y>, |1>=|-Y>, W=(|01>+|10>)/sqrt(2)
    c=t*(1-t);return arr([[(1-t)**2,0,0,0],[0,c,c,0],[0,c,c,0],[0,0,0,t*t]])

def trace_second(A):
    return [[sum(A[2*i+j][2*k+j] for j in range(2)) for k in range(2)] for i in range(2)]
def trace_first(A):
    return [[sum(A[2*i+j][2*i+k] for i in range(2)) for k in range(2)] for j in range(2)]

def spectrum_matrix(rho,eff1,eff2,side):
    lab1,E1=eff1;lab2,E2=eff2
    keep1,keep2=(lab1==side),(lab2==side)
    # The retained output of each branch has the eigenvalues of this
    # product matrix. Indeed actual filter sandwich sqrt(D)*R*sqrt(D)
    # is positive Hermitian, and D*R is similar (D invertible in interior).
    if keep1 and keep2:return mul(kron(E1,E2),rho)
    if keep1:
        R=trace_second(mul(kron(eye(2),E2),rho))
        return mul(E1,R)
    if keep2:
        R=trace_first(mul(kron(E1,eye(2)),rho))
        return mul(E2,R)
    return [[tr(mul(kron(E1,E2),rho))]]

def characteristic(A):
    # Newton's identities; because A is similar to a PSD matrix all traces
    # of powers are real. In this quadratic field, real implies rational.
    n=len(A);power=eye(n);traces=[F(0)]
    for _ in range(n):
        power=mul(power,A);traces.append(tr(power).rational())
    coeff=[F(1)]
    for k in range(1,n+1):
        coeff.append(-sum(coeff[k-j]*traces[j] for j in range(1,k+1))/k)
    return tuple(coeff)

cache={}
def entropy(A):
    co=characteristic(A)
    if co in cache:return cache[co]
    poly=sp.Poly.from_list([sp.Rational(x.numerator,x.denominator) for x in co],sp.Symbol('s'))
    ints=poly.intervals(eps=sp.Rational(1,10**30))
    assert sum(mul for _,mul in ints)==len(A) # all roots real
    ent=Iv()
    for (a,b),mult in ints:
        assert a>=0
        if a==b==0:continue
        assert a>0
        l,h=Iv(F(a)),Iv(F(b))
        ent=ent+mult*sent(Iv(l.l,h.h))
    cache[co]=ent
    return ent

def certified_twoletter(x,y,t):
    rho=exact_input(t);effects=exact_effects(x,y)
    B=Iv();E=Iv()
    for eff1,eff2 in product(effects,repeat=2):
        if eff1[0]==eff2[0]=="C":continue # exactly equal purely classical entropy
        b=spectrum_matrix(rho,eff1,eff2,"B")
        e=spectrum_matrix(rho,eff1,eff2,"E")
        assert tr(b).rational()==tr(e).rational()
        B=B+entropy(b);E=E+entropy(e)
    return B-E

def main():
    x,y,t=F(9,10),F(19,50),F(263,10000)
    p,e,u,v,d=params(x,y);m=u+d/2;k=u*(u+d)/m**2
    assert p-e>0
    N=4096
    # On each closed interval [i/N,(i+1)/N], monotone G gives upper:
    # (p-e)*G((i+1)/N)-3m*G(k*i/N). Every t is covered.
    upper=max(((Iv(p-e)*G(F(i+1,N))-Iv(3*m)*G(k*F(i,N))).h) for i in range(N))
    attain=certified_twoletter(x,y,t)
    assert upper<D("0.000450")
    assert attain.l>D("0.001110")
    two_upper=hi.multiply(D(2),upper)
    diff=lo.subtract(attain.l,two_upper)
    assert diff>D("0.000210")
    print(f"One-letter supremum < {upper}; two uses of that optimum < {two_upper}")
    print(f"Two-letter correlated input CI {attain}; unique polynomials isolated {len(cache)}")
    print(f"Strict superadditivity difference > {diff} per two logical blocks; "
          f"> {lo.divide(diff,D(6))} per physical carrier.")
    print("All intervals certified by exact rational characteristic polynomials and directed Decimal operations.")

if __name__=="__main__":main()
