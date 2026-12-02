
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import tuple_intersection as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Q-TXrNT46Ucfd2}Z^`S6EVFj+%?XA`rCoa0^99<q~JLGNO^C>{by1p?7der!xj7Xd;qXn+4_7>2L&_v!KL+p@Q(`~3KIx9xRrzZ~tK_V&-F{jt-0EP=_iP4A;Uf%fVMAMG9I{>$UXZU1lsgd0HIEZENZcPyGAx{rrAU%)7@d;jI=|6^}o0n-H#UPJr-`%d`l(Qm+h+eMoW5iY4{S1ium$bSKoegh*;$>>g;S3vj%2v-Uq634bZlNZNKXg-Jn<Q&%2fIm9+N!*P9FK2vamEIlMqr)tZ;rr7ImGW&VU%XnS;+>4^<n<WG+Rs7BJ}iZ2F$jmc5%R_YZ0UG)>l-HE_@wi^apE!STPxmDDjq^k<Sky`lL>6Y$6xyg`;Tv<Yu$WHUz;qDR})8OSgrsFsh2<NMhf;g#1iRGpo~wdO^3A);w5GZ8g~!*71(TN%8&_$0FdcA1k-E;9(rzfGtg}*+HSPKS@R+_YyUZOsHCsssd|nS2;J+DTF+rT4aA}b)Vwi!x7N`;KgOfO3@3OF^u#fi`KXHnsdk~~TTe@~B;@Y+ByN+FJlV{V+RUC3fQ^sWKK)e1ob~{{8TAIBs%DlurioBXLP5tox@fFV$;@pd;bT`mha-6$)FnYRt%B`Cd{+woQwF`QB4zQ++X6b?)86-}H$A#}<xYH5C7(2Yo5+PFEsKPfiE=INnVnris2qhUaa4i=nI>k|mD1;jG1ALGo!|?*Mg_<J(h=898fh~z$IQkJ?gtT!b0#fg+_4)|MPnu}w3vmV+>+Rlwv?j`tvv5QGbZ5sq<b(Zcm?gc)UU#lwFPAspSC#385Yp8rt{49kn&SOpEzh!26aIj)IjyzSP~}W>u<SwR-b|nDdXo#o=qeQQjKXqF*`Gwf~oPAECQ=BHBps)AQq*_><oyTRtChqP}_(2bkWL#q5#k83=+vGFJ18|p=FIEL7Op>mCJ)yzc0MbcAz{wK2$QFT?2rVb^yR#>}>!bYaeVI+6S&=<!MyG*eTk!C(KT9N~J<sVwOT+aA$yZp|B!TFQRr=xSqO9BI^jNayo{O?0womI*F!H*3s#v)Io-`tb}tjG1=(Un>*Q1?cpiMYTqG3(uXW9zn@o!z8qVCj`9B~)>)|>8KgY|2F9(g)NvqE@puJiFge<p)iB+x+Cnw=Oj(PLu6DGF;r)==YN=^^+LpA92r5cc{xm8P0Z=ZRvsXnMoUHm3MS8V+s|xC-9Gs43B2G)Zrm^q}<VB{Kpmo!_I0>FM5PJ$PP6gbGAp1|iZ@hq=-a&CUDj78CbwXjusG|Ja4O#z%26wSulT1LGZoqmOi`6yyM4_#suDmLl8AT=0s;<@PicT{^)kT?If#$bph@~HL`6=^CWe^@6FJ2hR#UQ;1hw^nOGzhf2)kk)VAh9g3X$MvC7W;&eBFns`DjaJ`#xkuYW|wN^mTgIvtz@YR@8(*VS@A_TZ!lM}CoG&Lvh)*`YuebOq=%^A#87Cit$}`+Mk@f7y=4RaOh_gPHc|Yl56N2ET%=kMlcF-|=vH2~jY>F2+%me&YuePj2}PkNeShB!q#uylarM1AqIlv^`VqzF-#DU&aBL}#%VjBtGzGn=j(!x7o$Wm>8OeQONlv)B&8Lr`8c_M0>=>x>p>Hya7Uq^b1T9;B9dkF?-H@AK%~u(TIn8IE^R1V<H+Bj@>?#ZEhbSV2ODcBIJwRRQB*Yl%j=T0=64r+$m!Y3AsPhe{)oA%8X?#wD_4DB-v>XA*&cr7)s$lNAln7d3&29GTLOho9Onn|^YJwfpm0t^=*BN0ZAh_f7H0@J_Uk)(y9ES4}uxQns22B7Uq)%PZsSOit5<0r%3zIh>YkJ>WOn4&>ktZaxJvv4ztWC>3W9A7lN)jyPOzQIJY)M|FTfv->g0-Frv|oW<KwW_Q@0BKfF&(1$+}A(LXkF||=MLe@tLP=W;4UR-hbEZbWejvhRT|X_;OaAk7S(A^lF2M*no~l{YEEFrCPcw?go?ze`cxyfJKY(S0P(ZS9`~@==00yI{gNA<uc8vG|5MDsK9x!mcC5c>6;a`GDJR2UonFvb<ku!~@+qKolSdao1aq7vdxI4YTmIfe$aF*{vDrJn7okhX<Yic1-Ce9At-)r#1z+L}Y!@tOE?)Yp8jABPB44u2;X|U>K!3q9oB!vFRGr~<o)mLeOKaRwcHv2rJ!1^^f;}$3v9TgkXXYGHb2Snx%kze6u7s9(<0t&zq1H#vx-X_-_+Fec0Wh+LAh<y?YXu4EId?^m;?J5zh^+TJw<@irxG0C~1>C3Jx2D^4o{2%y7T&|amS=PsA8TzxMf{!^nZEEk|1H3VWzy`W`kxwEp{r9E?hY>Sm%SmzGqT}s^CN+O=^O}!us;BFug?S')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_tuple_intersection(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
