"""Verify the optimized one-letter coherent information for the decoded three-carrier channel."""
import math
from itertools import combinations
from verify_three_carriers import gauge_embeddings, singlet_projector, compress
import numpy as np
from numpy.testing import assert_allclose

I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
P=[compress(singlet_projector(pair), gauge_embeddings()) for pair in combinations(range(3),2)]

def params(x,y):
    a,b=1-x,1-y
    p=x*y*(x+y)/2
    e=a*b*(a+b)/2
    u=a*b*(x+y)/2
    v=x*y*(a+b)/2
    D=(x-y)**2/3
    m=u+D/2
    return p,e,u,v,D,m

def entropy_eig(matrix):
    eig=np.linalg.eigvalsh(matrix)
    assert eig.min()>-1e-13
    eig=eig[eig>0.0]
    return -np.sum(eig*np.log2(eig))

def G(t):
    # stable at t~0
    q=t/(2*(1+math.sqrt(max(0,1-t))))
    return (-q*math.log2(q)-(1-q)*math.log1p(-q)/math.log(2)) if q>0 else 0.

def calc(x,y,rho):
    p,e,u,v,D,m=params(x,y)
    # All independent output flags, including six shared spin tags.
    B=[p*rho,np.array([[e]])]
    E=[np.array([[p]]),e*rho]
    for p_i in P:
        q_i=I-p_i
        F=math.sqrt(u)*p_i+math.sqrt(u+D)*q_i
        filt=F@rho@F
        B.append(np.array([[filt.trace().real]]))
        E.append(filt)
        for A in [v*p_i,(v+D)*q_i]:
            flag=np.array([[(A@rho).trace().real]])
            B.append(flag)
            E.append(flag)
    assert_allclose(sum(a.trace().real for a in B),1,atol=1e-13)
    assert_allclose(sum(a.trace().real for a in E),1,atol=1e-13)
    return sum(entropy_eig(a) for a in B)-sum(entropy_eig(a) for a in E)

def optimum_at_radius(x,y,r):
    p,e,u,v,D,m=params(x,y); k=u*(u+D)/m**2
    t=1-r*r
    return (p-e)*G(t)-3*m*G(k*t)

def main():
    assert_allclose(sum(P),1.5*I,atol=1e-14)
    for A in P:
        assert_allclose(A@A,A,atol=1e-14)
        assert_allclose(A.imag,0,atol=1e-14)
    rng=np.random.default_rng(20261217)
    n=0
    for x,y in zip(rng.uniform(.005,.995,120),rng.uniform(.005,.995,120)):
        for r in [0,.1,.6,.99,.9999]:
            best=optimum_at_radius(x,y,r)
            assert_allclose(calc(x,y,(I+r*Y)/2),best,atol=1e-12)
            for j in range(6):
                z=rng.normal(size=3); z=z/np.linalg.norm(z)
                rho=(I+r*(z[0]*X+z[1]*Y+z[2]*Z))/2
                assert calc(x,y,rho)<=best+1e-12
                n+=1
    for x in np.linspace(.01,.99,31):
        for r in [0,.5,.8,.99]:
            assert_allclose(optimum_at_radius(x,x,r),(3*x*x-x**3-1)*G(1-r*r),atol=1e-13)
    x,y=.963,.218
    p,e,u,v,D,m=params(x,y);k=u*(u+D)/m**2
    # Distinct recorded thresholds in the physical interior.
    assert e+3*u<e+3*m*k<p<e+3*m*G(k)<e+3*m
    imaxmix=calc(x,y,I/2)/3
    ibias=calc(x,y,(I+.998*Y)/2)/3
    assert imaxmix<-.0059
    assert 1.04e-5<ibias<1.06e-5
    print(f"Checked {n} random oriented full flagged outputs and isotropic limits.")
    print(f"Example: x={x}, y={y}; MM {imaxmix:.12g}; biased {ibias:.12g} qubits/carrier.")
    # Scalar boundary test: any A<=Bk gives nonpositive by concavity.
    for k in [.05,.2,.5,.8,.97]:
        for t in np.geomspace(1e-12,1,80):
            assert G(k*t)>=k*G(t)-1e-15
        assert abs(G(k*1e-300)/G(1e-300)-k)<.005
    print("Checked scalar concavity inequalities and limiting ratios.")
    # Near-onset formula for abstract fixed(positive) B,k; evaluate at predicted t*.
    B,k=.6,.7
    for delta in [.005,.003,.002]:
        t=4*math.exp(-B*k*math.log(1/k)/delta)
        A=B*k+delta
        f=A*G(t)-B*G(k*t)
        expected=delta*t/(4*math.log(2))
        assert_allclose(f/expected,1,rtol=.0001)
    print("Checked near-onset rate asymptotics at exponentially small nonzero t.")

if __name__=='__main__': main()
