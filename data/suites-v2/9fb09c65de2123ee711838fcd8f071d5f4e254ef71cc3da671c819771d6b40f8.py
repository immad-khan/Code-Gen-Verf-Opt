
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import and_tuples as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?SzmFU>6!z@w?%i&3+!7#yg6v*GfD{o)$4N*zI4N9-Al)@--Hy^Annj8b75@T9nLh&MXriP*%1IQFu8FpaC5nUsL4X9m=e5UvexC7cE{fjHeD=KY`2G6)?)a7v;!=6sgP*<{>mStzF$6I(=m4%^hAOqF)(tA)8fH{$FjQ!9-D#@Eb^xbWr9nY!h5GTCb$0G3)U*K@F5wi2(*}hf1w-mJ5U(3_Wam~rM$^cx*oiJ^tx0_Y@4T-+S-n**U#8JxeXV}bH|o=(M)zUv_gcupqMoLg`k#6M;y)1oYN648;QBd;zd`(kXmtUU04f2MfO?w#gqgpCSb%s`KU2*>Y*}%sFaLn&VXk}(;!&W<m;z0;A>4Nu+YH^_PT08{%#MfV4feJLb(%`G^Vz0Q^V{cyI=puofZ0!LLOne5hEN9=-`9W?Vok`oIHN`XJ^#@kzbl0LcwdX7j|u>`uV{;0{Y{HszeV63*w`yyXz`1-k$bdPuU}t}op<zNpSUBcYk*y2zJKbzX^Vd8j78mCVqF|nZ-Q7D>kgfgp0|@_=(}q<Q80BYb)qc_%sY2sIp;upNS_&65ujzPNj-tcnS7wd0T>I6t<k62FAaM0>lZK8;m=PYHXehq5QPs{JDoJ4+b%U#Us_FOVK=gEmxFq1V&BfA5>V+-322imQ$PYB0gwQAi+FAw$PYRml?<BRn7s}gv*&9X(9!em!Dwja-o!r@C~n;GO?JmcYRBE);+4PS==plb-|p$no}AL?BwR#j8@x@S#B6x$G!41b=-KNP$7_4w-mtsWG$a8qyST~kVydEKqn;+Vp5>!#roim7a;7NNl$0W-HfcZtAOUDy#Ix?{ig)fNmrodLP?s8$+ZUEnB!+<NXfFtdBn-)&qCKNx7<8?M><00ueAbXrJAbShVn24_lc*?5ZQ0w^hS>T&wO1>$SiZip71VRSuOjCgcn*JLy&i8Hhvdvf#gPpSyd~kz6X9<3xJyCF8ERePG;nC-<?#}qgbbbrD-hk>5WYRj<lQ+a>us5uQnZ0TpYSNgmpPv-qVtJo6y)z{53>Y*h?-K?LqS0JYzoVA40v@qDA5DXN_fi;nbXsNOT-mn5#UcJW6G8yiSZes(xLQle*z4!!%?usy^8DRe{D=NsU{Y!013pCq5hacGl}TIT)S0*h*H~P-yzoz#^Iiy6-@J@0hNGChth<Fo0Z2o%)*$j%R3_7WsgYnkg!LGdkRPZBmkHQnz%j%JcbTe>FTm)Z&w>)gLan-+63QqbJ^nvwy2`xh=+P<4$v^yHFlb?*r9ErP7`=G?KJT{rEHYzMO2^LtqcMoyBCqrl#Q}=3Oa+Wb&3wj2ZjGsI+M=`+LX!9`<hD17+V3)3+mw5-nS7Fq1%XhaRWdYJkg17x5*30+%nv8!o_Mr);i>|GOoGW&{o<c1lmw#!Bb^l6LN$+O>$>jGXtV2Ol){%o6scZ^{Y=n)71$yq327%g(1fO>S4Gnsi*B|vgnR1z;!t5<5mjg&R;C4;G@0;rE4OmzXU2B${YumVK^lrYuax#WTiuykS%Tyq7!9<X@_hOl!zr$MYklSc)%5CytO1&T=dff-crIyt(fRu*K<?dYpgi0dLC&wp|u_@!*iRVPFNJrvV@AF@(>7>Lz_BD6p&NClT;eZ)*PXv^q@3u#W91hZ-UX9*-c3vpq9<ixLfL&1p?`|#<(NO5*^I7*ceZs9?=1`L(iN#TVv0Bz@-_JfmRx#8EV}IRXZ2Mg>zgivw?^`iN@|jX-Y(0Gg<*kzE0pg=>NeGVlV*i;$ILY01|-eUC~6ZqJuJ|ia4P<)Z5cAeDOAglE}u}G_%33z=f<K(h@_gwf2`R>ReGeG_M5$u9j$lJZx=&By#dBuo4>OjtN7Wss9JaJf46')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_and_tuples(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
