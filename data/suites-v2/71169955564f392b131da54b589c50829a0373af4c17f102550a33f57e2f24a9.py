
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import remove_lowercase as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1EA%WoS+7*D7hAwgOYLTVaU3I`<Mz@x33A`oT$O8kDriR~bvu3I-w930X#wB2hZ4&2~?gb*AN;=ln^E(oqjhzk<p&>oOb|A7h#BqRj8YwzyNdcN72+1bsS<`PRzW_IR#{(j&0ZSMA`rly`fa(7z)&}ORb#`4ZUiy5C;>)Tj1H%MzovbnVV)yztxzByRZV*2Nj_3fRht4H+@`;Sg4oz&&bm8D*8tFT=fRNk&#UAeaUPV+`v(`J=aW+_)FRcb4%&9<{dO{UV_D;vFBzECWc^(FO{#_C$Lr7w9x|JCSg`&)G3rF1vDvAmh@7vC!HRCnupjs3Ojt()uGY%-l)&KJwodSk7%ZZA1IdKSErbczLi5w;(Aq`1<l8TT&`1#n!cr7{JA2omhaQiaZS&f@`f;0aH;o=}G$aRS(TU3(PS!BNG$Z7DrwQ<*1P*J#Z#WDPD{$|~4`=JD;w_LLxB0@ma3s3(!Vv5k>q=SV6uRYegTS&PrvTGTa&NfuV;fMzk$j^>>40%mFK2Oc|k)jXA$y^}5B`DEJL4G6}u6R-%ofyr=a*02==UTc^&X3hi`{z$HRq*<b_=N6Zq*~RNv#Flkjp^(Iv9A42MMG0Zd`OG+HhOBQR;*!F2g_O~uND1YB^AV%FoWWrL8a>DHL9>nD;jCdCw7g7ATJy=YJ6n(EurvHyGwytvAb1#B4b?H{r~@-dL^I!5-d7IL{b&Labj_aOnq>jsbV-`sRmo7pIAj5b8qIdW2E)_4I2vAruSx}qy5FG>fM8?L3C0vjH;4p-2!;%t{2-?q9#jN%fH8m<>^MVH3=w#Pk-p;>eX242r{qve5Q(3JoeDH#+q(K#AU`0wW6Ap|k;KnHUd#(DyCRCi!#^Y0PsnahGS}-adtG<V?=wcgWa~Q^J<&Ybg{+z+e-krrK0vmO0y0<Ru$;V!05mU?WJ7Qd?YeT(C9)Yxb4$}97jYM4Gy%j}{s>#w8$@Lb@gQLfc~_2wz$}c@cD$-a#A_7Ct43o_C^|uruy@i5D#z?il2{<PEX{-~6dOLzV#5`h5%+C+AP9GO2us4G6)-&VARMPGx4Onxy1Z>UXplOgu~182eAPYG5R`y|amH(^+p9+St^5=&maatd`UY!W_e@ueNxlbAYN1F><>3j8hr>Y=aG3L;!%#A&=}U3UmmsSCFU<@llg9H^tv|qREUXFuOLbg*`N3dbLQdyR*KS9FuE7rPMdTjQ#bV!OMoD46?2__e6v4@&(&=++x64@NKQ(5}ITTGi=4dmAFO0+D*oNAI>K2bThN7Rzb$PP)V($A3<i4Udd9YO)mv>i(GE*bcy@<mEX%A*d59{Y0Dl4X>kjs@MC9ToTPIKK1zu1esJuvMAR1>xLya-)IsNY6nWG|t2q||5$W$C<6XY||AkCSAOu?mpKon10m1@e|_Sy=cSYq;3FRtU4>T^eo9bt5FL+EQ?5Oa3NeTBjIsu+^7Fm_#3r_kz6($}H2XXb`0}Gia3|^_-J&CzYQFiq<!+`7$J0L({DQ<*^5XOwmzFMY39MubC-?aB$8J+^-YeH6UhxGxgsLvz>sz3<PDAM*_%8f)fT%%8TNOO}50efAE!~IW-AYyl0a{IQKM23$S9{;|N4{wTeqdz*d4QL_T=Uny(a|(rBa_J8BC_-%-$6D4aYj!}wmBvPJo{93xpUL&kwOcfth6{C%WPWc88!z;f>%)Sr_Cg18F<Fi5%;EJ%V107ST?{%{y|(Wo2p6qDQ_|4+1nyw8~{;R%roieM17%99HUE!d%@OZTfb@H8FvAZuV0mnYtI_zA(Y;^p^1M;-OQqm}Q__n`KMpfjL%849jCq3dO<FG3!6@H5-+hS+Qa-#kOYO-p;yUO!MjKTIe*FkW_Jhc9E?k5<MYg?#=t6;qbDGkpUeL7mC9GS&TzcGURHxEd54&IxI!t<f2Wi{MM4zsZeLLb)l>;I_{e+~Dl!FYMJ|tq8p`tE=)EOqKAUqr+gIL>O$)dKLo>2W1@}3Rs6Ho{(og>U%-XS4n?8C_2*{0S#>36CT(~^1U||h50V^&BJk`fX0bzgZlCRF+zl~$k)9=05Uj8;;IW{*?2fyIL26qZ~l#(T@uHf%=z^94L4_Iuc1z||Exrydd^?crp;dtl)zt`ApYN%uic`Y1YupYg%z}TR0tM{jlFHkoqMY?=h99X1C@V;S25W;?1ezRkWZyhvnUn6LTWF|s*X0jQtRKpdvL^P%rx*7Y2CT{KcG(}WB')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_remove_lowercase(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
