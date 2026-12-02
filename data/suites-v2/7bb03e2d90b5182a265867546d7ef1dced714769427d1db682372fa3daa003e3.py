
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import maximize_elements as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02!Te{pJ2tLhaZk_qMj@d}p(&yP#*K}5pU36kP5k(XflDwQckzWu25$*S%udlCX|J}|149{-*@or50{HvRWxjioJnP9rQ_RF<zAH-??bzXXA;Op$E+@E)QCU%`O;x!NBKE2xmK%79^AujJfzkzfM#jsG!g1xSQ@5PTY{rn*2ai$C41*qJgcl)u9`a!r)A08LX!y)dmbdF-t7oOwYk22jqhzFSQ7*Q?y>Rk6SYK*u71mximzhdb+Fyo%kqo4cA>jrp@fL9On*p(1T9*xpLM4GAzp(vdJf|Slc6N<W%^D?l7Rl1&qRHRbW%W!~I>kloRr#Yf@wC)TLq;zsk7$6j-)6*T6ZWQx^-*-d@`qkUhl@QvtIoQ}{&x+DHD*v4|R$ediS?VHI>AGkxpe^rVX`81<Ayw@<_j>ExljFpkm8gO>gsTsb@}9tM%aX=cXpB(IA`B23_K!|na{DhwNJXk(MMj3U!qqoMkh_2RTmrxEh_0}yzRvPU&T(yoccwE&kULly<AgofnzOzMzi)t0^m5;pdpVUKI%?w_G|8iJ)zFNMR_&D1G@KWTcU1d;Bjw{1Z&$0M3OJWzh$0o9GcTWPr(#6{o{tNuns(IiMC^Y3_i<T-D5BXpfh=E*clDjnjkWEve&cA25bWAEyr-dVf9P}U2-cO(2u~73;|T)s(nXMah0MDk&8f-LAboM9f=nxYK8CPQ1MLy08r@ivllv^i!@>iN5rK5ZxmQEB#;rB_?;9Y<l|5ecs*hN4erg}RI5Itu{U%S5V`UHDXHi{uOP_78qYJ5;@=Z^(BRbF>wApmNrAU=O7iaB#0|bt=(3i8LG~6|DdEix3I@=Y;!e_f;Est06D^fLOpOD74TSxL(HJNa|U~~PhXR55V#P(aZFGwTi!ODEn?F|sYJ}?5L>=YfNIT4FSml2$utQ@@{{f=my`C!|U_b67B_C5_N-4k_9=;m7{-fpKvwZV-`AxEKj1k%O#<)AI^Sw}sK?UX|!8kHSIYh>le#JU^vbX$JADX&5pBk<j;@i||_L;R+W7qK=(=kMgQHJh+a=cfl4iS<(2f46!mjpXk$mcO}omHi{$LFC@0W1IV(oeV~@tYjj~uCHWvw4c#lN?|Ha_DWPi#ICQQ?ugc?qMfR!$S4Z!I*gBU`I2MdN<}e#!x^N#Cmt(r|GBzW_;P?({VG!7+@kF?v^|=&>n8kHao6pi^sei7M@6dqiv(&fPS$b_5V-DEh&sN#0iy9$Upk*)QQ^1V>|MR?f56=&2%|TLN(jq$&$kHiSN`t#ALU#I!~')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_maximize_elements(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
