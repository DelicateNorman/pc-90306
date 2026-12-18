"""Finite checks for PC-90306. No external checker needed."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, exp, log, pi, sqrt
from pathlib import Path
import json
import numpy as np

if not __debug__:
    raise RuntimeError("Assertions required.")


def close(a, b):
    np.testing.assert_allclose(a, b, atol=2e-11, rtol=2e-11)


def path(flags, k, seed):
    bank = sum(flags[:seed])
    i = seed
    for _ in range(k):
        if bank == 0:
            return "bank"
        bank -= 1
        for _ in range(2):
            start = i
            while i < len(flags) and flags[i] == 0:
                i += 1
            if i == len(flags):
                return "slots"
            bank += int(i == start)
            i += 1
    return "done"


def dynamic(n, k, seed):
    # Process one slot at a time. b is the bank before starting the
    # current bit, or before paying for its batch if it is the first.
    w = {(0, 0, False): 1}
    for t in range(n):
        nxt = defaultdict(int)
        for (b, r, retry), count in w.items():
            for ok in (0, 1):
                if t < seed:
                    nxt[b+ok, 0, False] += count
                elif r == 2*k:
                    nxt[b, r, retry] += count
                else:
                    payment = int(r % 2 == 0 and not retry)
                    if b >= payment:
                        nxt[b-payment+int(ok and not retry), r+ok, not ok] += count
        w = nxt
    return sum(v for (_, r, _), v in w.items() if r == 2*k)


def finite():
    checks = 0
    for n in range(3, 12):
        for k in range(1, 4):
            for l in (0, 1, 2, 3):
                c = sum(path(f, k, l) == "done" for f in product(range(2), repeat=n))
                assert c == dynamic(n, k, l)
                checks += 1
    counts = Counter(path(f, 2, 2) for f in product(range(2), repeat=12))
    tail = lambda n: sum(comb(n, j) for j in range(4, n+1))
    assert counts["done"] == dynamic(12, 2, 2) == 3*tail(10)-2*tail(8) == 2218
    print("Bank enumeration vs DP:", checks, "instances;", dict(sorted(counts.items())))
    p = Q(counts["done"], 4096)
    ks = [sqrt(p)*np.eye(4)]
    for i in range(4):
        ks.append(sqrt(1-p)*np.outer(np.eye(4)[0], np.eye(4)[i]))
    close(sum(a.T @ a for a in ks), np.eye(4))
    err = (1-p)*Q(15, 16)
    close(sum(a.trace()**2 for a in ks)/16, 1-float(err))
    print("n=12 k=2 infidelity", err, "%.10f" % float(err))
    data = dict(mode="channel_protocol", n=12, k=2, p=0.5,
                kraus_real=np.array(ks).tolist(), kraus_imag=np.zeros_like(ks).tolist())
    out = Path(__file__).with_name("channel.json")
    if out.exists():
        assert json.loads(out.read_text()) == data
    else:
        out.write_text(json.dumps(data, indent=2)+"\n")


def surprises():
    # A nonlinear, adaptive plain-packet code. For each fixed flag
    # path use exact prefix masses, also enumerating leakage-only fibers.
    images = 0
    drift = 0
    strict = 0
    labels = list(range(16))
    n = 6
    for flags in product(range(2), repeat=n):
        rows = {}
        for x in labels:
            a,b,c,d = ((x >> j) & 1 for j in range(4))
            f = [a & b, c ^ a if flags[0] else b, b & d, a ^ d,
                 (b | c) if flags[2] else c ^ d, a ^ (b & c)]
            rows[x] = tuple(f)
        leakage = {x: tuple(a for a, ok in zip(row, flags) if not ok)
                   for x, row in rows.items()}
        obs = Counter(leakage.values())
        forced = defaultdict(Q)
        for row, count in Counter(rows.values()).items():
            z = tuple(a for a, ok in zip(row, flags) if not ok)
            branch = Q(1)
            erased = Q(1)
            for j, ok in enumerate(flags):
                old = sum(w[:j] == row[:j] for w in rows.values())
                new = sum(w[:j+1] == row[:j+1] for w in rows.values())
                if ok:
                    branch *= Q(new, old)
                else:
                    erased *= Q(new, old)
            assert branch*erased == Q(count, 16)
            forced[z] += branch
            strict += int(erased < Q(obs[z], 16))
            drift += count*log(float(erased/branch))
        assert all(prob <= 1 for prob in forced.values())
        images += len(forced)
    close(drift, 0.)
    assert strict
    print("64 feedback paths,", images, "forced leakage trees;", strict,
          "cases needing a tail allowance")

def ent(psi, systems):
    a = np.moveaxis(psi, systems, range(len(systems))).reshape(2**len(systems), -1)
    v = np.linalg.svd(a, compute_uv=False)**2
    return -sum(x*log(x, 2) for x in v if x > 1e-14)


def instrument():
    # R, remaining A, outgoing C, B, E. Direct conditional states,
    # no entropy identities used to generate them.
    rng = np.random.default_rng(306)
    for _ in range(40):
        y = rng.normal(size=(2,)*5)+1j*rng.normal(size=(2,)*5)
        y /= np.linalg.norm(y)
        x = ent(y, [3,2])-ent(y, [3])
        alpha = ent(y, [3,0,2])-ent(y, [3,0])
        z = ent(y, [1])-ent(y, [1,2])
        assert x >= alpha-1e-10 and alpha >= z-1e-10
        close(z, ent(y, [3,0,4,2])-ent(y, [3,0,4]))
        iso = np.linalg.qr(rng.normal(size=(6,2))+1j*rng.normal(size=(6,2)))[0]
        for lost in [False, True]:
            sets = [[3], [3,0], [1]] if lost else [[3,2], [3,2,0], [1]]
            before = np.array([ent(y, a) for a in sets])
            drops = before.copy()
            mass = 0.
            for mat in iso.reshape(3,2,2):
                u = np.moveaxis(np.tensordot(mat, y, axes=(1,3)), 0, 3)
                p = np.linalg.norm(u)**2
                mass += p
                drops -= p*np.array([ent(u/sqrt(p), a) for a in sets])
            close(mass, 1.)
            assert np.all(np.diff(np.r_[drops, 0.]) < 1e-10)
    print("80 direct branch tests of measurement drop order and conditional entropy signs")


def stopped():
    # Exact probabilities on an adaptive fair-coin tree with a stop
    # decided by the variance, not by the sign of the next flag.
    total, lo, hi = Q(0), Q(0), Q(0)
    reached = 0
    for flags in product([-1, 1], repeat=10):
        x = v = Q(0)
        saved = None
        for flag in flags:
            a = Q(1 if x > 0 else 3, 4)
            x += a*flag
            v += a*a
            if saved is None and v >= 3:
                saved = x
                reached += 1
        total += x*x-v
        lo += max(0, -(saved if saved is not None else x))
        hi += max(0, -x)
    assert total == 0 and lo <= hi and 0 < reached < 1024
    # For g identically 4/3 the normalized positive-part expression
    # is exactly the positive part of a standardized simple random walk.
    for m in [20, 200, 2000]:
        y = float(Q(comb(2*m, m), 4**m))*sqrt(2*m)/2
        assert abs(y-1/sqrt(2*pi)) < 0.06/m
    print("1024 adaptive paths; reached variance stop", reached,
          "; Gaussian prefactor control %.7f" % y)


if __name__ == "__main__":
    finite()
    surprises()
    instrument()
    stopped()
