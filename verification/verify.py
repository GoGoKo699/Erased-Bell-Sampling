"""Check a three-qubit mixed witness using amplitudes and Bell projectors."""
import numpy as np
from itertools import product
from functools import reduce

def kron(*terms):
    return reduce(np.kron,terms)

I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
words=list(product((I,X,Y,Z),repeat=3))
P=[kron(*w) for w in words]
g=np.eye(8)[0]+np.eye(8)[7]
base=np.outer(g,g)/2
p0=np.eye(8)+kron(Z,Z,I)
def report(Q,eps):
    rho=(1-eps)*base+eps*p0@(np.eye(8)+Q)/8
    phase=kron(I,I,np.diag([1.,1j]))
    rho=phase@rho@phase.conj().T
    assert abs(np.trace(rho)-1)<1.e-12 and min(np.linalg.eigvalsh(rho))>-1.e-12
    means=np.array([np.trace(rho@A).real for A in P])
    assert np.sum(np.isclose(abs(means),1))==4
    assert np.max(abs(means)[abs(means)<1-1.e-9])<=1-eps+1.e-10
    doubles=np.kron(rho,rho)
    bell=[A.reshape(-1)/8**.5 for A in P]
    report=np.array([np.vdot(v,doubles@v).real for v in bell])
    for A,w,a in zip(P,words,means):
        sign=np.array([np.trace(A@B@A@B).real/8 for B in P])
        target=(-1)**sum(W is Y for W in w)*a*a
        assert abs(sign@report-target)<1.e-11
    return report.reshape((4,4,4))
for eps in (.1,.5,1.):
    u=report(kron(X,X,X),eps)
    v=report(-kron(Y,X,Y),eps)
    assert np.sum(abs(u-v))>0.05*eps
    for axis in range(3):
        np.testing.assert_allclose(u.sum(axis),v.sum(axis),atol=1.e-11)
print("Two different exact groups. Every singly erased marginal agrees at all three gaps.")
