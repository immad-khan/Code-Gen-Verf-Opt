
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import two_unique_nums as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~#rJB%Df5bfRDU7vUFxStJ&C5*sMEOF8$WCRCTi)4g^#9=;*kOSZ>>ztf~e+ib%A-)n{iGT=5Ejc1RG82&cBb^Z8u!-#$3E`_AP1STwbx(IsubsS|>0eb>SJ!W6_pDOt*wk)o?`O1c5618`ZUap1!Ip*&ylUveINb(Aw%~QEw+F*wjUM*l%=`(5jygD`Bd^gF)}ZOmUR>jmT0Zh!^@_H!-u*PdejL&_`5gev0L+$Y9T1qIS6nFXFxQ~ou?FZJ>)v^If+1tQl{pkHTVMfT5n!pz(>yXwLLi=qPZ9_5*+()&3t*(m6jY_9A4St#qg70&C+u6q$<o1^ijcobVi#nu7bvOqpmM|qCrX;laB?zdW5R<zBduxGYImBgyLTPH4)kT0e?GK&@4ve{*&lyBlU@4hsWsia^#s6SC0>I_X-&n5tT9z)GyKdDjM_lSymR4|Ki|Ib(i*nVLm@OrSGGKV{mH*?9be0Sx%&T^&FK@r=SulBz!89>NjFS00_^Uiahf^PKs{YIlPsUMU#i@<B(N3aBJ{P_VqU-}wEDSs*oUk5xrpTu@iB=skfCmK3exRQ=jw&k50RL(fJI^h<AlAPYSqi(8e?T@&WaNK9V3#)-&v%;VAF_5<As4@e&$goGm>D(G8m}>h4taOjx~mY1gyu*gwJ9pYXH?MrU^!4ruv%hOawQU-@{rX`yi}@U?A#4vI8NEMaCt5?%sVm?GXB*3cMf3Gy2wOyH$)c&5SSm9!F}u^;PyMm|e8d4>`V4ZnzkIUO~}H*Q8&oDoak%jH;CG4P3I;y`#2FTC%WAK_(CiH<5KWDe0a`l}NjzFNrj}7#8|)H+|yq%pQ*mVYsIFJirS8F9IBww@r#Lf%KmR-^}tdVSC(Pwg7VptZ?Kyapn>xUmK9_G(~MqJT#s}iGFq0Zu{+PQ>^BM7^{*7$e#US^Td(gj;`gd<>hj}R1tD(U{{GgiX!iU=W6&`azMBhTo-1p4~Iida^0vvLNjl7o9_m382J^hYDOGLN1Zq_%}H0oQ@3t4NCt9$>B<P2cn(@uig_(THjK&+UY!5v*Uf)-(i?6~|8;<q0B-=i3Gh~#iN{S*B@DM0aGX2lW>yv}2yvI1uA%9PjT@-b-jaE1<M@@zDQS~~Wk0R4?<z6OVScG`?aigEk%nOw!NV}nrUqOfC9`Q<U$P~$1>aIza0$^%^Itu6d;781uJ5ob@E*YX03QHs0Gw8_>69%)ic6=K%t?}JM^^a#N{Ca2&X+<Dv#n_blri16F)dX<YlE;>!7n|f^Pf(4lG}~=DwD7OX7vH$L<p{Iq&;d|&h#hO4f?mWR<(WqHyYU3VX3w&B2A-~p7ojfTSdk9uDOQiU$fq&Wa$trrDVDZojArkc%tGEnIJ#zU{pgtuwnND*p(ZTa{%W7E&yDN(OQy~`>vApvSc)oC4TLol}Z%8S}(ny1-5!I>-C$laT1jf2PF+sLK>emSc}3|qeD?@GB55{+F%D)AGRc{beWpKztySkRY#0P1t8K=;B-s1>k7cf0NVhcROs6+Rrb%R4}W}a`}R(Db9Z_5+UlLaq)kigQ-IF^J_q;$;7fq7%A8E2sNAZjOIb9;h}UaMhGDxg!|tyEz5)0a;5&ft6~DDo1*@?~qHmX+E~r7($nwty<(8Q0lyY35V-kN6FvD4Ey(7Q3aof@OaK3Q`$eG!ORJ+nuvh%GgC5Gp2TC)MPMr~t8(@(hcLhS1YYXX9U8{|IDP>L55dKJx?$Q{ywR;|*e{)Qpo`qF?E1BCAx=WvB2tU6<oLpc2*)fL5)s}>inf2JfU4rti5R`c!yj_~AJ')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_two_unique_nums(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
