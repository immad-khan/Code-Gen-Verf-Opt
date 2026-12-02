
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import lateralsurface_cube as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$`gEc{J2p93Rif(n6}?9n4eWXj5sCS5wzosTpg^QW%rl6eVeSM0%Evl$1QOv?8J+OOi&OH6lgIUSq7q>paV3o8J9(&U5cSch32KzTfZte81n%{r;x)2#rQtCfzE9e)?sogNF|D|1I+9;G0Sj76r-@MOb{KDGNv>d}!$8(`fV=3x9;N0AodL>64~><XPDAFXf}8Mfi+T7Lhf!^t)5$r8n?hkmDO}u;`f;fR%e1_!s=%f|=-HDmq!8h(1V}dAEpYN7uXdm(|z+%9elcmi4QiiSGYF`O?2jW8dh6vPz!$ZUCE(7aP<}R?Yar2*0Ze9u$Xpnp~GP{+I)7qMa(ZF0uoV{wKq2!;V(WPKshjm%}}RewucyImRfzm9X)J#t6>OAESJu+=xmJP-dlzL?xaRo<XJ196;TPm@5-5#hAlg{w3`I3CioW*|x{n4A;p2<!8s0Fo%B0&%ED=s*f6)`I{@FywdBdpV<2daNcAOxjorxD6dnmXjfzw(T@;qRqw_CdjMwz-mK_O>coh7Ds;;aL!BBC)Q-2zCpyK=xWp-tLorO>#JC@OJBaSu&)TH$#TLL2j)_!W%}0#T_v@|DC^Z34s<AjJ>rlZAV%JY6R16tgcg@KTLAke!UfQh7Ciqm!b+W_;2+7;hnwil;+^V162o)J<a=*#YhD;5bF>)$SzWs3R4gkm5T0`cBr5JJSTr?mpYXjg12~${O*@zLlMCTyJd(_3f6KbMxi<cOY+2}5=dW5o-nS?IxlP9ueT7z00m3;ulL^lmrFA-wo;fGt5DHSMY-l)~PS9(N@*n+DZ<h~t1rCXh6S*j%%`OP<T>Hr%l{eFo47I7n10UR_e&XJum1F$*w^m4`qV#4z@>y=f7)&S~_tW_GCYQTv1!iqRn0jl&!B5!eH&wH#XF{LTf<5;UOID!8%bP?jD=3y(4q!P8?h+QCbA8-QDXI-#6%drn5D#HCv`(@Bv;%P+}{^k&KsTDKJ)QVB<axb2bGqs4?M+Qf8xQ{si{w`c)6Yp7z5#Xe5x8@`OFyT$yWZ_^IMglmu6)(mjJ-W8lxjkM_=uu*=m9R1usXHhlRI)Pl6-ETXR~+WJZ3Hlvshp_CzJ(FpLykQm{<{E7bBLJ3j<3YXkjn*?Z3~T2%(~?0`(C*ixpJZ=MpB3vH28(YhXoQ0HeVb23v#Jh9;*wv#~^08PF4IprUj`<Qto5tZbNj`K>e+VE8+q8o!tv^woeia;(A?1t5LQitof6bSwyyPHodh~+8zLkVqbe3rAY|Y%AEBQXrd{6;io+2#1m7<2WG*GJJ9@<$`f~f*w%!Ra}OqZ=x1C3JQsRSC35&1Mh>%oc-e#_24Q+7RXLUfgKG_s#z!4cJz-OwtOJI`?s`|J-PiUOy>OjmU(Tw__=Q7Z(x;nk*ZBa>zCE~+eS&T@gLLRFYjeJbxS7}lbT7=u+Jwvl#)&2M=tb4r_L%r??IJo_UpxAoxdA`{BmZdMrv!}nJ&M=1XhhrRPC!KEnrLGCoEYCZp!)>fqd@!Gp74>lhZ`u<u$qBlL~P(tUq*DN*(c>jVe=jUEmu2ctAA+6$db#z)YKX68{bRsiv)edzH!L2<nQiqK-u)qq`UNs2-a@f^d(Fblj?jY>?xawQ8}OD(OSX<uylLLF~{jqLRE9e1`Ik-O!G6LTD$@NBEj_VYkAf=C}#QrKhnCDh`GA;*U#q-(e7}o7reZiMeL5Xuf^8Ajz}R-yBp$YTZqldY|qqja_|N)+3eV!^jsx8AC17Cj6cFq-=3~^pPKX``c@E{D!Y6E%62f=BD~s{(Ay=^N=3ibNFmQlPhV6oC3e);uAsS*HE2hr6>bR2s3vw4$aj8|o`$l;bfui;&i;gv<<UA(VxAX(*($SkY@^M_+`K@8GQAM>Kv6;Y)#L!~LBGw<FC(A$m&5q^Pe_*d&iI{gU8J6h-v7#`{b>)oi1)A1=Bb<V8EunkUcyq<`9uc=`wo8mCkgGQ%y+M|$BeQu(r@%R>3#-M(bhY6GCTDM<z=v~2I3zh6`i!p9S`6UDylEHEqZkpF<@nHn&+QLFo<+5vI=%y10Z9#E<)pZ6h;bjUE|d9kRpnD&rDamZox?Gis_6%Z%fdd+0oS<)Kv$}{{sVGlEn')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_lateralsurface_cube(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
