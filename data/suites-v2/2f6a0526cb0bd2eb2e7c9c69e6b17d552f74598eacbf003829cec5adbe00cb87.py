
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import median_trapezium as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|G#Z%k8H6n{V|3dWWKrPWfZxWSS^T;>eU*}l33;&j0&bIFDo4(dx;wiz6m(NJhdW`<@N$QnSFEPl~_a4}Anr~`GznJuEtj2l^T!<jG{n(4lQS=f8`^__d}eYd<1w=eI!ckemB-|zfs@?A-ip2|vQsXx;;ZE<T$nYt(vxz@-vhCNqX3bn;c?N!un)t1HDVxe{~*p=Pn%9NF{Yue?Im1oIilT+_5q3;e3Xjhq>`p9G4I8!%MKKib{or~_0da}a!r~uv#2R7QIuxu>ki;k|UAlN(O{i<p67AY+KG`ODFtA`rEKCL}yEijhUiIODPKdSCz+F$WrA6on8H>*%wXKPP?fBe59SveuyJJY>)1&wR<Y-8-Jl~xoE+_>{Xl^?!VybuN~UKj%sqZS^y)4q^TxktfA5*ZDI>=^0t200#0l+Y*cg*b;NJm)%Wj9)(Mtr5yiP_^sMfnPD~*UKl*oxkLCA$RJ1(GT3Es)OU7*z^1R%S2~I)1F0MqC7`2k5@}(CJWmtL_D@v*m76Zm&s<o%!EGbYxC#z<#T@NA~a%jJ+9}tiDJ7i;n>dUm$BOujwb52IYqc9E}lCzG)}ZmfmYM$&tujf&3dzb^sft8JUGrf5$8Hyf%N$dasoS}b@aV3U&ANn=jS>5^^ef`1nMBR%a|{UOI_dJ)=Mn~2>4G=C8vK_?v&ZRU`cT+;tp{0Otv-mOgN1~>frgnC6>G4HAjFlY95md6#lSZ#DNlTJbJ!cC0M{`<gV1SZ>n&inl|^)w&&{~%gi+`+@V3yX#lL9`|t+F1CE2eV0Rs=60YtC8J%<@p7j`G+F3D!M<%a23|eSCz}%p`MBHuX>IsR(z|e<vLUd;8D>WC*c5-L33-Y?O_18BWdaUNW*282p+sODrarcXGr|pyWNQ|ZO%jXrjgG1S<)I$OBMrx}&Gc1Dsz>%pcmrMWyHkrk61Ea$T&eaS<!iHb66dD`ja+$5IR}e?ErklakO{JVK{`7qwR9#e8Kb?0Q>wJ;#^wT?UuA~_3v1DJh6gv<G2R*%!ZPhAw?+g#ehy65v^zehmV!}XiTTdou?&Ziz?}Ve@RcApl?0EFYx=fE%P~X$v2snp$8O{MRI2WF5dT;TT!{v(>ssU}|2d74Ub_!|$ou^_#oT2u_U;nL6Syzl|fOFzp_H11dw-=M+Ob+rAbjef^`Zy|@x479%eX@qsS2XtmBrqbtz8T4#IfD*++Ib1*vEiPe_ZV78(|dCE=D#qo6}5P!;&RLI;r*y5gKLnykh9x1-EEo+*}1yR;K<GxkioDiX#d6T3$@RO3I($fjA{`0jj59U2g@kt(-}-NN(pQ-V9wuv%D;3TyOo3Xx?Fx_cYBNIzX<3C-fh0}aqyM3C|+nmt#7BK&guq`f<y-G@7P*8*nENZA!T3J{kQhdsPS6f`1azHHH9*L;(!0u&l3HJUsA8w|0)SQdl0_@#sH()CyTLPFddlxKP11)=_p!{{QCXc=<VuJ&2n?eq0wv~;;bPNI`jAr`o9G=2KWVyHicdqUpkBQ405WpN86j{%4Oxj5o^mAGwQy_p39RC?JD7Fo8M@ZB;EtKz7xrH;J(D_&RlBY314&3%#$gadGxc``p$4}J^}_jQ+<c3TDy8S@NZTnD)b}I#LxB~eL|p1fV9e0zjS$GE}(3@@7;Ch0PUT$)zLo8^gD{@217p#o_^>hTC{&bZT%mah3s4')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_median_trapezium(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
