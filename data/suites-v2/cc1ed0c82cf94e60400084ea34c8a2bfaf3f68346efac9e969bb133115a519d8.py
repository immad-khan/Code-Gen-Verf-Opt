
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import right_insertion as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~FZO-L0{6drxg_nxCxMDVI7xUru}dtg$U1x*m65mCs+N(qUeu?Wi1BBGVK39L;mBE*PnkwhT~EqjZQh!#eXgl&R016hmO^oPxznS1Bnd+v<yPmt?-bI+V}?svZPbKk-_MNzcaLZ$PsFYYXM1zzx1+x=RFmxQxe_^ZK+TKJO{BYT!B8Y9n^7fk}K3Vwo(*$Q~9;-wZmPJzc*5Fx`boCO)~d$!67VB-jHyQW-U=w2n&iT4n%xrS(FRoAc*)y`tp*Ijti(|u4kCw|1|9;n?pvwi!=1LoW@-JHF8=4;<~=gE~*j~~XKZ_!QTUGr`IdXH{q|J|SeJJypk*9=V0HLTj2Gk-tr?7sGAf6hC4Y{l)^DPSj6u$^%AMqWpt8cTqR;}kY(?<QgOW1bQvtV|%G$|cl7Br-rE;js?WP9^-}sT>1T4uKzHR6I0+(=x`_@{IQ>53?{0T#pmoh*b^>1HyQu<U#9*3fjtKnuhIGi(xa@?|63W*U2uO3Yt?xpBEcukRGTXnE5n+FWaJ<`o=?3wRd;w9tXHE<BDgu5@gPPTUuK3q%=Z7L&5@qp9a6{R?%#<PFN(9MITEzp9;VNs1^wp!#(fMY6Pfglou!xGbACWCZsHEa(S01NG*CmfQA>Lc*seE#=@UAF4QP5uAuLgJtOFrqzTmt#lf!*b%1AW(<7rwlcSz;2&gw-ZEBpbUOT?f6TH9NHh$^7t_NcSXW8(3JcHQYXzw&2!*fW?EWY}dqlc#eG*EpZT0JgBR&0Y$s<L(z7?`rE&pRPY3{3(sTP<Vc&9`%3MpplHJ`jbT!6w#Vg`3W97p)Z2-YtDvIiVi1W?vj#%tS_#_HVCwFmn$lmLM7AQBmVx$ZzDMkQKrX`b0t#9-58~Q+I}6_Lg^Sa&pUSx?D<!l;F~4+JHCE6`Ji_jcW`CqePy-Nln2ezg-dM3qI7FTlQJ%joz}1XMExWRo?9f(oW#s_n0y-yZ0p(GM)P@SH<1sW~?~CAQ_n(VsfOQ4XGi-<Ig&dfaBr}WrU1aK7H&xfIb+dyaq*nlH-n+;13jCBmkw;z$b7kNdOW5Zed6m3k)FeHkcg*+^VSx%D50#5*z)1l{Mla)`|X$^B$61IoVwf#wyAhk#~|onVEtS`3Qb4@rz59xEIX2#j%5q>e8uJfC=$1i9jPs`mapafxP19xqP}#NV8GHy@&O)gb5@KqCl@ieu<1I=@7?)0Hru)K=SZSw7AwWy7qYX=6Q|5fXH}tI^svJ5?fRn<WEQgE&(oZ7owL(M1G^;Q^0kB9;|uLZas0jlksI>vVQo<hpwD?aaY%%GJZH`PL6GR)IW2C!JqU1?}Vz<1zIhGa`zu3=ZI4')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_right_insertion(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
