
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import multiply_num as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~dheQXp(6rXFa?Lpz%T#vR|AthLmKOhE)X)WIF-L*%mK}hwY0UAlDtf!HLjiwkAb1~YOpqMm9v_)wP7*lKuCMu$a(i)LSg`$ns216i7mzw4RNja)gcV>5IcIIaG?rh@z@osMB&BuH1_daIEcLD%b<c_=apUrtX(L9jkK#~i|to~^QdP^BT1HX*}5sMv;$ENl1*q@MG(uo4#C-0}3v=T^)Ao0PK5Yw@CnO>>0)df`8Qr(#8Sx+!xKb_GF+_Kq7N*esp{(*ZN2Q0S6Kpan<N2Xqs%*KSIw7(C(FRjLDNx2_=KUqD$N@SKXbXiiiqwfz%`Qg-5PF3D?0B@5Ij{;lTd`Oz1R1>;HvEt>Xd`dJryyL+2OCdZ5a;ix2w{;m*q@=&0&i{fsoq^;QBuPkaLNbl@d`~IS4z!r+wTPtxKxvO?SA#??6|=+fm>ensvG{9CKy2W<l{)z*F{`Y5U|YxP-)?+MacXGwB@{8%d}EtTAHjz=Mn@>4*+I2TX;a9K`ph|X1N59+Y7Ww&lc>3r<^)V+VRViPN_}X+X^v=Ow)>QF=eV(`92b&XDhNmluu7pvs(z3HPy?k^Pqg+e{eB{x#Y8lqwB22G{;u`@ut**+$Utuds=iFwc~CX*`e|s>u91gVMW|SS9L`u6I-FW=;Y93f`;tuHv+W4?iN3z3{YJcdh;m3`5Hp-53A|lm5HJ#<lOTy;pAvoHLgj(;1@%-2K}@VzWmq<mSn++83_2L+xn)HmC(zCZ8HU%7KX`1?6CcSk&VJRq=;eyuQ4(ht&?d~|2rM$DO0vj{z98*F1g4ogXdcKQ!sK9kBB<#9y5G68X^@UUO!SPxZ?sOP13VL5!3r{7$icNY8+`ya{A2LOx?sx;De>9PL}7^9cCM*)tZ()g^^xN|+v8csylclU4s``YhCrrI7hT<0nA|j+0<rM9vXakeBzf{lfn}p3*RBU>B$ngTVQ83()Gz_WX1>G;jwib@7BWgDC^*8XtD%-KOQ06)Q`$z?=buf)>nJd%mT69&(P=}Mj;{?lLCVwr4|L(4{Xcp>+<E5RKsKr@5@O9}LtG)5oPIf7_{6B0WBB~Nv3aPW(JyfdE1rFCnz`Y~o<!jwC5^Im%iA@3FV9FBn-}hc5;9xTc&#G{^ajVZd`o3^z1cWDj&k5?#@I)G^Rr!x`>%xgIJKW2i^bv;g?R@-MKuWetMrVuZ?5&ex=v7$+wkP(ZZQW}z_`KFu}^GY-crA~IKgv;mQ8yfeP#HqfZ)Jsv!08waYCY2GI9{_iXoSM^yJKirS+VcNRGfyf^G^j1~>?(ED5ii5S7Z|9{r0Hi|S?VX%5VgyNrLnvU<-Im39}l>`iw`;Gn<(3YpYDNymI&z9=ZdFI{n>KBYfaJvlhlNDAqNSp)K!Lz98i=SJs@%&9F8J-+6oDncgGA6t3@=Eg_rF|(>h^?Tb8CEkBka-B6psXba!d-Q5OU1>VU&!m)kVkQgW1Y~TN?k<JzwMbN_Yc47>eHOu1alD?=mo%qZl3Xj$EfcUwhLO^X1x$AZM7>OQ5+)^=wShV0p=<0^<Cu-xQflVWP}SW8_;JBf;wSx8_t}C&4s}}GI4u1fyZ60mvI|qu^AISk=(X<MtB#Ld8=x~7GCz)o=X~J|o(9muMYd4ayWzRSgCTn18S9#8>T0#j@lDQ?jQM7_mYg%=r#fcHxd!_BrJnGP)<Q`XF)FZvk;#k&N(N{Q^Dg6{tJ>dDb2dyb%+sR<`O2p{eIZKiXgRU&k=m;o)Kg6h4h?ebm1RVj$B~>f(Lfr12_9B>HP;u<_vJTlZ3qj39}e}FqX`_=L!X!z7I3~5Jf;Lik0~cQb{{!te@r1UD9cwXUR6zA$B;hs8~w?JN;t$pA@kBDe&`eA4yR(8R8F`ax@z#<AxHiNj3BW7')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_multiply_num(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0.0001 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
