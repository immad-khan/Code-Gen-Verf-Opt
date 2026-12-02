
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import filter_data as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0o_TWl0n7~YwoSSW47W$CsEEut-pF^mxd0;NOCwuPDok&6w9W`zZcwZMr1kr<*9LU{1OM8m~EqS3fE5lK{x5<mh728D!(B4`W}%ff>%M3dzK=bSU=pUckb+0M+)?Cis^Ju`F8_kaKOT$ZaFBauj4x+<yvY|B=(^`;O?HY`uAO{T@c@6Y2;Ov$vXce7RV`&Os=8`_fnFQHUlUtApAw-<kEl+1j5zp{(I+>ufr*s9)+kdONM0(^VqVthN*(6-@a_1<ITqrTdz-jm@`REBXNQN1DzNp5G@NSgr@c@hoB=yf2d95;@jPePv+xN#JHl8uY1$haUun?CMn)(0BLi6G65Af1DN_BLM0C^~{V)-k#tuuNiIpav7FY}x$2-c>18v^C_T_B0pMEwyfVKFu06u-W_C)+JG2Z^}wpcG!aCX56}|dE`&;Zycv&Ite(y8YAGQ;^E__;dKGf6!N!D*F%(X1`9Rex2IAPOt8?yb{sxJUuTHWbRtz^bIM9=wyYf``(KEQI+rbG^yNDG$JuyjCcezZmpQf)O;Iw{O(u!t3?3CFY~)P4D<{E~V?fPD`%?#MA;Nc{BvC(YR#i8XG<PNu+G_OSF4DXZrTTUCN0rQMga2vZsYs}U$$=IEX<a~CH$#LL<I6I9S#I{1yao`rBPPd<^AZ!cBPMPkM%MlG8Sf1<zrw7z&=O;#`ub8vpE0yx$f(E2N>o8B^IG*<P*5)@s1MY#(PG~e<Ty>)K~Y$KV&Z(nwBLKP{HYbS3K+A?I!_N-=Q4>IMuqJFh3#bBqg|l7-GTC>dtJBIKl}M4&EO1%M1gP_kte`rDYv(uo>Ar0!EJF_m944JkOvQf;@;y_m&@VBJ`{Wimh}<X(?Edi$+4S1z30O4<n1~I{N0qH=Wv^3(Hw|$0$${gt1Lgd>DJ})(e|$5Tk+yJ7t$fr-o6H5(0L{S`T<<wBDlgOh6Vk|#zH@v+(RaXECAhRmpQGKVOU&>@fkwVuGjY;d?VQq9?@vev4|xnW8<|>#bgSNdxFL%z6&Kp5F)d0nDqS3A5MlImF=sAi2@6e^+Jehgu1<zZ!Njtb3l^^k1RUY*tohjU}n$H?oh+0gEBiKM9gJ&o50HK_Apr}5PR;sS+N71m2OW~^NIGys4FAJ{uBML8N>>R2|c-tJE#?lRTgH4ce2H=@vq9)FTP&KteHgv<0{v40xK7jAonVPm5V8Xm5XZyRxYl`-(JL*e!*Ng5}elD3q>Qy<GBxs79ZLIKJ<zOG3Lv<ped7TnwHc)R0|GWi)bcpReb?V6{QkFh=Q&4pBwh%g-D$9Ii=^^w2zx&hPgd8;J3l~-t{~Q6iRGSY^6}MsIa;;Y0X){BQxC{kze--m1DfFk+i9a9j`@8Drs)pOxuN(+>A0HiwBb3)e7WQEvtM9S>-FpDn}u!9D}TKLeP+*lVIYf1Puc^1DWQmC2kXSE)A54It^!dJJjJGB42u>E4ft>NRL+_Jzfh@iAmAAoW*?>i4-QG%Ho4}?%X~8*P)5F%h{zZTK+Q9LA)<)BhKX{pl>-D3KSCWM~E!mSBNa$SBfmGREsR~j}}?vA1kuR9~D{TuMt_~uNB?gQYzNwbe<%+`|n+k9(uAy0j+6qw;rgP3<OO9GMYq|{HB@7C>i^=n{(*rW$bnsJX5r-Be<?;I_`KS(+rA2b3w`TK*<VtK`W>`0qX8_V*6Gb$lbT?=Ip){OiW)!5-u*@*_(JU6xoCB8NhK44-%u#ixH&fmPnY&7-oOrDmX!`L1oO%#w|zcLg8Ojv>BHNTIQ{pq!erZU&y{3@g0{pO?>uw(h2vBoxd2irP*2oWQQf_!C8P$a-;3?e;N|@03_^B@V8I#<#2$q=l^V=`ZmkZYK{aTLC0Wva01vp3Dbj9!1Ea>jLy2sa}e@fml&eNKzlCZap#ggxS*{xCcGcXkE9-^qM3@e<AWQ$v-UhtV7-zP6!}iTN)n4;Wm0gmf@2P2(&=v(y)&Ue^WfyLQ!sNF1rBS1#Gz-~kVQe?V;-GU2SfQih;y*!;}(9OH-qy?Re@5M(_Bn$anCzlF0H-&kq>;)!bL)2<zt7$ipE8f);H?r3?W0Oz%XT?N3IE~Wq@i02LewDBEn@69h(DF<_Uajr5Te9)9t~@$D^mKCp3m=U5gMjJy1$O>#%L&i`T)S+0s}Q$v4B^4({@rKRI89<DB98Ap_AfzzmL91xR3bgs{Ywf_u(%@QUPidd90(#-wXm_%dX%L*SN&A-8@eX<eW%{K{;Ft%cgs$A!s2N`+3!H>Ei%acdIiG|tuzi}vha8Z-R|3YT&zO*`|1w0{R8pqgP{?$Q;{UnETmbPe3<H<;`G4i0u*(vYDWk_HF;2?gy<NgEj5BBcEb)e|an')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_filter_data(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
