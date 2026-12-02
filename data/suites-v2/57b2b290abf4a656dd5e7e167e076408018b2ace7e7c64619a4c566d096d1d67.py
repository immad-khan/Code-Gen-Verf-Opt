
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import extract_freq as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02z*?HSA43<P$ww23`<F-z(XD{Lj`qnM<(49I{Ch!&&2}%SAkkl1@$wQ3L6bRz{0p;y)mSq?9mbV{&N=+9x)qdP8t=Dgbp&Py40Dar&^-3@3)hp#-)^1NgZ`@N&|3FJ`^`32rgWh>Na1Q2y3USznI27nCBsp-id-Mk^NF4faJ#OX}TcB$#!!E?(L4R9=#_lwI542f-ggxd0_W=&KPkQGw&__+b0DaQ*XQ01m`s<KeBxytS95T%~!z&fi=RR%UrjG2V(r)8A$Lq>J5!s?KKBL?^tZwm9f&xNEVfOtVLs4!Dsjz^Bg6OneP@U@nL*;xKPFC&$#&OJ7^q3rY<&FKTfDZ*96?;epWMiUuCl`zfR*OQaFb+{7O$V5iq9g@kqC6%xe41zGDs|j`vP&RtEv-YTflz96C^ZmDE*M+dMARARS51HG82GBeoJDSeF0lN0)SDAgJ<J*;$cZ#})3o_KN}GAdLRRW=0fEMuSGi~zAsS9n1s82*lB)4hJ7n83aK?L`U1u&>KR}eN;t+WkCIj3+PWd@O8|j=zGIhPGxuug_7U90IT6ze0!0e2#oDhauB<+U~W+2f<QKf2rbv}_O01PN$M-;Gc63$$LIQZ`4I3*F1IH<5w)*?4X1Wr*!R7lUS=#tYRBw@et-8GLpDSS<N_(gtnoGRn=#Qo>ib<D#2O2EM(pxFbNT#pR?)Z$sw()3jH<!@UAf+b<6XP1zT++82C$tb{D<{=>8I4Gc+?^zdWJpGnFdj%{pUm1o^_7>%$cB0FqjU`3(9yw1s1Lv#)O#_36%+Gx^Q`$2NbS7;=<Lx$!8Ot`^xP)dbog4HiA>NG<Huo`&u7fVg9SPF3cf^i3x|x?s&8VRe5wB$2;zJ2u?ZTzEKv5QNdQ0R&=RtlXs9^+xKS-9RaX#CR`dYe7E|(B%2$uvvl9DXd^9Xo>Z%OA71v_Bi?5y;Byo1as&*vT1c>B!m9ElwsrwOqdN+TGRAhwOqA#Z+yK>bq3+0^bIK<hoOwHaR%HYk?&#Jb_aU@yxG!vQVyit4mA1faO!A_Z=NdE|W0ve7p#fu+W(3l~4R;1SS?6F_RfOp?%kt`US0L3%7eWVcC3E-DN`4mDEP?^xStjWMKmB+<A`d#hZ6cUKEXd<8qt{r0|&cV)vS2BUdg`Xyf=XASPB@|9XC!8sSm3UW9R@LnRrMB3`o19)8>jzK699Pkp)CQ{0EB=O-HIc?3tc}9AjH0n4Bjz8*kG+r09J{qTE$gLoAoq8Ek;CuFTA~%OE7frc$m~dBIL1uVeJ>|M{GKlg3JiR#1(-<z(XGXt>*s?Q9uNFuSI=3JQEM*#Bxc@}~1I<6YISIhH_JKiD80$eSZjPWU7dQQ*Gzac{jR_-rIVXq{9nm65XyBaEqTjvfrT&)_hb8Y<Sur0WJeF%JBHQK-6I>ML!W<zyQ=v^YuMI3wD^Su$d3(Oni~VD_zuP!Kv`NDo<zAh?%YQ|@Op;K+jC1+gly^&k8B@ij8U=I`phrNlseho7hFO6Dwg6gL=RpUMLQ&$SioZqd!4R9Il-?x8{CNqDQ?`P<>DOr~jY)a!6xPDvH`uAlj|)fTKg@;NU9Z>Q?awv(3YYh|u>0SD#7drhirxEzH6It&i2MhbeQ{3')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_extract_freq(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
