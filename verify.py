"""Finite arithmetic of the fractional revival and the limiting alias law."""
import numpy as np
from math import gcd

for q in range(2, 12):
    for a in range(1, 2*q):
        if gcd(a, q) != 1:
            continue
        m = np.arange(2*q)
        v = np.exp(-1j*np.pi*(a*m*m+(a*q % 2)*m)/q)
        assert np.max(abs(v[:q]-v[q:])) < 1e-10
        b = np.fft.fft(v[:q])/q
        assert np.max(abs(abs(b)**2-1/q)) < 1e-10
        shifts = np.array([np.roll(b,t) for t in range(q)])
        assert np.linalg.norm(shifts @ shifts.conj().T-np.eye(q)) < 1e-10
        weights = np.arange(1., q+1)
        weights /= weights.sum()
        rho = (shifts.T*weights) @ shifts.conj()
        assert np.linalg.norm(np.linalg.eigvalsh(rho)-weights) < 1e-10
        assert np.linalg.norm(np.diag(rho)-1/q) < 1e-10

def rate(q, s):
    t = (np.arange(2048)+0.5)/2048 * (2*np.pi/q)-np.pi/q
    theta = t[:,None]+(2*np.pi/q)*np.arange(q)
    w = sum(np.exp(-0.5*((theta+2*np.pi*m)/s)**2) for m in range(-12,13))
    post = w/w.sum(axis=1,keepdims=True)
    return np.log2(q)+np.sum(w*np.log2(post))/w.sum()

for q in (2,3,5):
    vals = [rate(q,s) for s in (.25,.5,1,2,4)]
    assert min(np.diff(vals)) < 0 and max(np.diff(vals)) <= 1e-10
    print(q, [round(float(x), 6) for x in vals])
print("PASS cyclic shifts, entropy spectrum and alias quadrature")
