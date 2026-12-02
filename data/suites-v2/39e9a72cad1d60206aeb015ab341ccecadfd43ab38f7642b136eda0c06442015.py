
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import split_Arr as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02!OOM<{5H=alj^pv#h=4Q#6fQ`RJ16cL4oPmg&1sWtKmtXP6%L$u9Dp+rDFOc3{(|`nd&-opu6DJn+SQLBw5!?~ch%R`<$877d-ZKm6n9ovH%@;JXD4!OfYd<NK!$5y0QnRM^7SPUVCjdi8z3;+uTErdAc5=n4qUF_6O0`P$=Zw#1N|0AV+K%s5Gu@NmlahwZp^?zV(B{|ErG&m3Nto*BFbN{FP=aD?(+KV(Z#dV&-K~kZ!Y`(hwJjm#f!@UWn9JkKt2HS9*|p8oHJ$t&eyGu4<T>j<pzyV8SD2uTy=wd9g5j&6krsi05~CB_8DOi`xwZFKt7tv-k8cxWCnM+4djz4do8KfN^5J;gtd~H!ZTBgv+lf8E0`%fPQ8tr8eL-q&`JnOG;vC-iAhHktpqb$syg)3M4ez+>K*5)>R6r569JgubP|;tn|FYG2ITYnYihGWWmc@A#tt^|+i=PnQ4+jbSzLDJn#;GFi)Beg4FUvbp=C37p;ns2ey}VJvE;kn=0M3D9qWQbM{rCqeS*VUCTLe7UMfn$t*j}Kji)A9OsKiGCzG16$qLbxCmrBU2N2SZHpnNkkUrgJjFM5t--<aIL(#X<IZ%m>v5ltJ-bkYq0Kwm-cQC~xcf=z`<a~Jf(w5fOIkCL`WkpyfNnJU=l&r!-uR$>{i-YIewk^zRClpy2JjUSRfyp)W3JG6`+HC$msSf2##pLSX-vTWchPZCCme%SIU{Neb0CQ_C5hczrRGmC+(27DSTOJNMU!v1)q;+02Y!Ek(%<&D`BG!hX-vjvy$lVM^<}$a~YyL;+dsmS3t(4{W*}@sv10eT++%Miv=G!7(YSJ4%F~!M23qMoz0^|#l4pHJ70VbJ5y14z?Fi;9HUzT$YL`%x=zdJQEund(i!D5w(Ft39`LNQ}Jtr0ISfTY`|b#K4f6bD5*iv>kn$v_63TX6tH9duE}Zf%^pQZjc%gaeDw8RWoz6taHXd1;H++AQu+GXnt!09u>ayCXK1=W()&-KDcz5%t_saJxP9^LgjUlKimU81LBmGG9QYN;#md5Fl8LR&Qt9sn|DHzEKB-S*!IcZF;wB4L|)QO5Bue?F9-KqZ2B!<BAN7Vp<83C$-hVpCT32L6;rLqxWg2J$vx}6v)>=o&dQl+$JG8fLmj%L#t#C2<6C!-E|?95Wg6)ahK0JwlsAi5&?GFm{m`VC7xVwm;pvMt`^%=;?!b05KxOFT~ylTO!kEe3GciKxu}g2TXxLOYZKAUwg{SnBJ?cW4GcOjcTy;~5lP%D`8W2Cd*kS&dMRb|WtMhMa)Z)71}`7)Ax3F@=lCVTa3uN{bBX@@nV-~!p!u@Wk+M=ByJCQpo5>L>0f1%}ZG$cDBX-8%@<zljD+G0(9g?+J0>C^MKioe&{qFaBn`iM7(>4b+2rU{^`$V>#PvkwI^`mW3%+E(bGd~X~5lSl|O{wl@?dz~V0r?roFF<~r*)wQm)}DSo3Yz)!L=gwe0MxVOlX&|$<2N9`1Nn6-s(AgOL_X=w2U_ovkJc(giIb(qaVn+aY?Sk9TVN^#%>qT0)gCB{vDYvt%Ll$vp!z*t^i{5t6VD5^D3x9@XX)I-RIL3IC_500>}`O>caiNI|JnvP5-Q4eTtaV&CUT$QmlgVqp)9y>)l2_k@E4GmK>h&oXNDEFbU=H|?MES|Uk@uZD_dUaFv;IQ{sHnYkXJxn$1GRzAXU7fAr(LMWEOkD!&Vwy23;;k9dk{LLoP9E0f-A|-^&BsEBjuaS7QGL>8R1W')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_split_Arr(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
