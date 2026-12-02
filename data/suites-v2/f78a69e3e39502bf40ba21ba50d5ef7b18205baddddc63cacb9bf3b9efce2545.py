
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import text_match_two_three as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~dhOKTKC5MGVD?ruWd%|SHrpc_E~xtL2lD2f>u!iZ=XSru~FOajxQhY*m#pWw;gXa0;c(~o-eV`g_&10i&E*Q2Yx{;DR|S*O$4Tf4qd{P}rvo=&G`agG+f`C0KZPqg4q2lj4>G|yn!7ilTLqCp|bnQW|%nJu(86b^+EQefxrtK<9xR^KePgwt6Zefc&!j*{~e5I!qSQJYvBdGKDMCpAIPEd^-3XGP7zciiHxJX8FpZm*9-b7OZhUrt77hi&bWs6pGE^}d#ZXiKZO93L*3cd)Qi$!s6=)CbFt7eWgcegkZ<ochw;mm65L?TE+9?%0@gy&>f+qmMwIOf!nj34;w>)KS#+;>ASPlj&B@V0~MeLVD6XD+SF9Ny4c{`-*F2l}4o65r@-5<Aj&bVxbYFrAh_L%|W5ZcN?essYAJ`?l>0Spe7}5l#N=by;K(mvb1Q+0;4;mCzXl1v|?nfE2k81TUs-7pntb4IhduOusH2N*nFw4mJ_MtK0C3MV@E^Tq!5FR&q5oQeip5@+DStp-qVF4nI<Wi$18tjUf^vMH*^$qU>FNzze7>Agk(#amjuh=?fy7BN-pW-!wD}6W8cBVP+6faL7RXvB3O*$%ulX;?EyrOl~*TL?2b0W`8I8Z!=_nYtGAJJRBr1SL)6q2w3od=5db!Fp6uG$<+Muds$WHUh+c9n#Z%!s%~0O(d9!MGotY37I0NJ1!sJ6e^a_1aiLc=0pXQRJb09qt*@HNa8j$qsc7UdF?5kVXbRqtzF69gSZ;4}bkQ(ac=LOn&wK|x*3GiRG1OdK9Xl}u%{G)X!%(RLg5otDM4Ojh4%kR|8^-21vx$9+p4|E<eJCXkOT)Jpf{v6Q9+hp~LBr@I^e;NGQ$PP|pEn85q2Mv?skKd;!R~Ko5|L2k8z>k(94&h;r37L><hU52!+JtYMx9P`p(I6e}D@29J6Aeax0gHo_!~')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_text_match_two_three(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
