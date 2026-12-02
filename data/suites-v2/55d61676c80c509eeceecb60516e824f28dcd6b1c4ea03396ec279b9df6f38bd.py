
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import text_match_three as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0=~OKTKC5MGTa#EYO8F?v!=PQJyElQD@4E*hAXfjt<;jf{gV1Yg0$vm%Om@gjH-#G4@a5Bv{a%-`@DaI&*I)zw|q-L;wCT``1Yce<y#`m3+L>c>`AtJUVFw)W)zx_guM%1ZfVUHP&<xtsqa&GNx?J4xEw!{0S{VLGk1T3Hl#nhkh(c<>M!mDVF#Yl@p^^2fycEp3d`Mjy(oYIwG2pt^CsT=5ws%SX}sfr+!~bf~fUDW36uRey87coX0o!p1GVJBP3s)pL${#THDi_4-LM<*0ayo+3-3b-llMCL-?4nt9+N`SG;nl|HYHexsNgI7EAONAap+`r(0&nIc2D^NC5LQ9vb0)#m~I6u9xuX+LaudA2_S&%(Mu(#WF(L=2=0;*bFez{+`x6{q5+EOw#rTH{q&Z6Q?75=2rhZ%~<GAp@1DW>uLpuy*VAOGsf~(H}n5y|Q_JC_qwFz%I(@tMj%Gq>D-&70BtU&l(SIK3rYiT!x2Jo5_9n_EU9fMC`UiQl6aZd>7r~0xwhTD&Qxr#)w1}h-qUt^}22*Xj3xra>)TEKUO3E6)H$+7@Rb0B7yKK2!;dw4tNij|B8#&;G<593pPeaj(U?^%KwH*P}b7!S-_?Jcr@XU3_tl`lP!r$>a5*vAyL_}SI2bL&nq&VqPOjdV$h4J=4G><O|K?or>6S!ltEY?w;^Nl!$%c3l2$0$6261?->eZUx=&2h6~DK`=(35Lcy6lW;RVKe2vsi!(M`lr43EItm$Ys@w3)Dd!GWD#c^f==OVNlLMG#Xo!C@CR@10{-wGa@WNZ5*QYHAo8Y(7p;40SdVuK3%kL<x<J*mXye<Xf@<)gr${Ss--~sW6KZSow-vO2<;j2p4&(XzP!(*B_cc_*IIuT;m6?8QA@M{SHyk$_3+n2Rvv_Ys?sHdBsrSi;>tI)xwf(L2_V%yKjdkW-U_69G~8+79Ee>LT+X--dBL4#dgeKt~eZE?x+$5PQ;a!;^YLueKM3>{y#SH&5*0i6UFQ9%@DT(l}QO3%<hY@k(49z*bi7oLU^2v(o(ymca|m|)`8Dq;I&d3NGn5rQS;RU+`<SYfSZ)s_#<iEH2G~1-lTLTM2-{)_e{{fRDPeEX()$FI2d!Iw?uS`sI5pSK|tSVH@WLcQmdL;c%jl9EGi8bMa@4L#+Q47%to`7?OA<PBZJHM$b&?-g^*Z5aN?q?!Bj#OyaCqpYrswlbI)THg&8yI8bqKl|H5%hE2~#1gNORfM6JVjIgpzjpXBWB%QyMT#p{|nSLL%E?_o;IuMi`tGJ^xi#juLA0yMwBCK4QQ')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_text_match_three(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    assert (out if isinstance(out, bool) else out is not None) == expected
