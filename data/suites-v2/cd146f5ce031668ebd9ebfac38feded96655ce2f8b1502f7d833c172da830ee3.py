
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_sublist as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0o@YiJx*6y9Wavq{vL##${>tZlW=EHks4-JSlhYm-b;+a^sq-6TdRY1&LTucmjieM|(g60Ay5D3nrvY3sizf>cqFM#X}n{t#Ovu?nq-G5%02BCA;E-rbqGcjnGB5kwMh?&F+uU+13loimxu1_FWg!P#=<Pj6T$=3s3u1dAXnP+tU&!T|sWK!s8W0?q}{U{Iq7t7N_8farm1t_&9BTmiKZ$u39=st8ipHB$x*)NnGnA~&#YRLaSrmYz%=)R<+WCDoWn(Xs@&YG}Ay9O-=Qc!xe)B^;41M>nrt{&#nJt`qVi9ziZ|A8IQe16-i=(YpC(F8tOpZJ07dpRzQu?I=x1Bq!NPp$!}E#%i{bEEhDozzSR9pi-8kx+QeJDvN%dv7COrR^%1Lv6(f9n9CbAZ8I)Z6C<H@>MRlK#VFmV1<=`&d+^655)Tlmyj~ND_tGXz6jVXd)DtUaU)$82E>sJxM|Sq@92FZS>8E#>=T4mHoGw%x+}<e+j!2ImI{oZlr<9H$*xn(XT|Tq!R7X>qnJCn8@o0+U_;@_Qq?D55lXCUgz_x=!`5oiCrNUkH92ZT-8n`%{O2&CU!7+)MvYgV-#-a?v^D#b_Y=|W|HqoH%u25H>WTPo2!Lv!_hmCVwQm)F3AKu>Ib3~R3OL#uYCmAjk=aR`}JQm~SP}5d<PoXxEil!3DR70HQd6r|7#bYZhsZYhC4Y3#(XIMVYCb*PbxvPKtkweFhHZkZ-=C-P5mHqtIty{&~$7)T;zN1t{^{k7hOX^2h(*k_|GiB{^Mf?7-K51AEHTLE98Mq=Y-yN!Yqb4WGUR5?Q2X`u6zbL=7^13*keO>92PWH~PI(BzsdZM5ou=LB`=+#HxY*CaVw_~KEV|RO7*Qivx<=)H7!W*VRJv^^9a4oAepTVf-#bm!$O2ancc>$)Vdf<Mz2vzOCO4w5M4Lkr_s<I*Rn6iP@aO>FV0<?$+VewG$(G;%-tc5LoKVTiY9H=5-z5ZG^z^XwHz{UmYfyw@%_1SnZ-Jlzs!)@3`O~&7mmb9Q~S<-0F^-X_%+Le~8cMF+})YUl9G$;jjeA`nsbLEmWHNWSL51z}U<;daV`N8pgJE((9wf#AE^%tFK)LK+w-k(9y>UyFkowOWA1J-WZj=+Fss*97OakCG!9;U$tgNL#nF>L1^Bv`osg{pK1#Tl2X14J*m%mqtu@Q(03iJ~Zo0{kW1Qw>q0oyhGi`qX(`sxygi53Ctkk30rY97JotwoE-8_>!cm;U8ak;nmh@Y3%f=z~Coq)6&h!(IYiojcMt^jqYowH}6Vo#!(9VeC_<pXRmA#DEQ6<0twA_Nk@7!cLu>Vr6bJ6)ZdZ9X{FlKmileCdY9Y|>L2la!CDXLCG2by<{+HONH}P1N)<sg7~+S?t*sBWv=4bO_C|6V=t0q+1?T}R98}>B;E>khI0wW6IL-m_0Eu(7X~52ZaT@2a3))hF42wzoX#1Qfq>CWJBKp@57w#=B2EC~bRQwhXdV|p$fV_D*;g*cfu628(wlRS-Wkft~8V924Y^+@`26!m}EN&Vq&>OXYL2e02c&|Eok!-m&HE3sd04t}z5N5|*j}cdx2g%dc4Yukhq`otg^T!@;G$xnOtEA%r+7c}KX^+6xkC!ge6SYB6EYYjh!YF*OxbU4K)E+vFx)Tc0!&P(ciB8}KdDB5_M7w+YuxHi9tsD35+hq%cipXQpCE8{E;A_t0O?!1q=osCWA@f5CZgu(+EHGXa-c72Y|0q+3b_<k2K0Kr}RAKTGwO%rlv<vjdZi~JDldE#hKHmpRtFY4$AuWL4RZa%eTFdN=jb)4Eyjw#W59ucLs3CN2|A*%{e{;z$d{AMfIgVIVVV1^I#xlopIRH-MhTML&cItrY++oa}(}AuJ9=9081Pa|?4?2@4*ki2v;jshCbfazp32w;!M2;nS9z#cr%Z=Nn0tS>~@e$ptuvbrcE?5d}54E{b14^;LHQreapW8w}S1w}*6^UW=)LtXRMWqddti!Q+j+R=pHK3l@?R3;mx2;~gBM*7l_~SCPX|7R?tdL78ZHAKh_sT#X0&bsN#?SuPob7|1^Db=(ekXGi{CO8;$PAO>Dp3o79A$IJule9Hq(H(w`V&I5d8>YdlPoDYcFpx@G5DuNEPOBK9zUBF&&=N3leRr5q@$uZAqVRlSk3Fp<q1am<EhE_zwd2I%i)2(;oJe~MSiNE|8-efA!Qlqt1I~@r@l<3XUb9<Mv%+ntcE2NvJ@wseC6pM-kap7l~ybvz4dnM&2!&1LHVrqoevVmwEy8?grZM^AL8bklmdNoD;6-Tmc0ZE_;GH6Y8NzkrG*yoN`iUusH&()HE^Vh!wDR$=(igj={_n~wzf2n5AGKZVE6)lQ<Te_Gd5nJYb+yoD@5G`x<Cdc3bMb$t=v$GHr;7e2e9;sU})O7c`crzMS7m7X=$nzkj-L?=IoSjMjyCIy>HivA_|)~gjl*!j}XzsMNV1_#2S`1gEi0lj^n(tlX0BSC6F=c|7b6UZ>>&_*BzB8`~&=IDOm')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_sublist(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
