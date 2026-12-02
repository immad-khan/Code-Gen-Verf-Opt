
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import reverse_vowels as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~FZ$!--f5PT2<2oaXBidAffupAH)oS$vYkQ-7I32{rLAh<wSq=@8C$)9k-Yq{I*nehwZka%2OZg1so`yGCs&1P#$hbL^YfBN08pP#;dNoAMtrOl1`{?dG76UfP}ZTFYzzh~c<Z2|ML(x&TU0rZTkYTe_5^K~o;-)QCV^a0B$<=p%Kz|PvnfsQZOF2)W)DFHCA7lt(C0i4Xhj-`(U(9@QtY<IB)zM^!Tk~i}zSXT+0`qeUuHW%_Z{X~m8<vA}p4WX!$m3Gte|A9Tm2>7D(sqQ^CvGR)WVXw%ezN?fpdsnzt<7Rj{r{Y9y6Y@=WC-&_ryb9JeBW{ljqt(qgLi7p|3|i3kfweKE)V)tr;O(jLs~hdYn2Fm3xMUR#kyKHoCo`ZbE<*``d7dhn*Ycbo0MgfhSQg;I{~dq4F+!E1Kp6U{6+SKnSmj_;A>iIq<AR^CQ$IvoadC<EChU3amEbA_-20MGO*)+-<Yc3I_g6=A6Qe~5<Y;c>Lpp%dXs&$zas`Rz#s~RW0>9<<U3A!w*@&uSC5Am7wZg|*nV*J-)J`Q?z-^fSpLc<UXuCxvkaG<TF(>gljl0p%yCcr4^!%^@p=%`X*zW%Be6LF-@aN+G%PC$j#umrfdBIl*xHrszP=^d8BVr&?{4A}Ho8je3H5scD31oXk!ZELsc;OB-6-kAVQzYm-#<>w&d7}wa%Qu=-2k%LmRp&yq_sgSZ5NR6?ULTI%cKl{EaPoPc(40TCL7weYcz+|SiXBU_ucJ0(*-v%(lA~*c-hWF0T3L!Hxg`*Z@ESO)I8^zd2^jc~#`i58?iLbzWmscz=hj0wyWL0U{@4|D@GcjT#%KW|r{5GoqVGkJz2tmKNFUi3TgSM#5=gS2JImyT&F)5{R`|HB3JucOG-iZ{Ig2o!+J5H^v;21#R39o`!r}&WCg?-LsXpjZm38o5b?ZO&)<5j12GOP`gl)9r8m%wVs8l3P+cgCC>mdHtxP~jk5!>a+P$zW>1OG+pWb_)2AhQ^qzWYi6`{nMl#-}M&t~Yd&5}1Ek+57hKz24H>`3ttUEh}CupS*X+=85DQezWasgzB?=mer7;lcZiFVc<U#cAP)c$)j!&GJO-Vq)`F%*AMT&jhTGYSB`RzpIFLw#8NjDM2nZwM8Zv+Ooz_r2u)hEwEdpW(w@}nQMcrMzV@q3QbA?{2L3@~oIb9j!{YrxW4!+#ozwS?iHVXO#dt=?&EzI2{4(=LM7zJSBGWe')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_reverse_vowels(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
