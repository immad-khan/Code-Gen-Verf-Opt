
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import concatenate_tuple as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02zTW{1x6kdC6FM&p+0vc$zETFIo-J#iwLlU(GwaEf6OMs<?uJ$3>Y%V3Rty2UUiqx0(SM;UoOZ(D3RjSng(Mp>ifVP#YJ}(b+=8P}n@z~xgYNX71#^dq$+`jJ|dw(~PNX#Vn75bxf)Ei43b$hq1k!~k>w{iy`y0L_|cTo|MPRW~?y!FX4ooTU|w=4JY8)S%0B|U!Xr^{t;s(Nz;A0i`c=FJs;Vr8q*(Z6`SU4PKg*R1A~N1fzG^C><;#t{r77)4~zx$LJzE8#Aov@en$tQPa$s%7$rkCdB_8pz*pQ>;mNh>d2mf+t`?F;8yNL>22XH?MPOtFg1wL{FO5&U#0OPD?=@9R~0T?kr-*i1pkhjP^l#C;d7-TX}Kjo4;@Uc6#jUev*u~>5R5Y8`^!@QdX^La?n!NtPA9K7NguOf-7NPsBkG)MAck2ozJEVHS{dAnpsSfZf1@A=AXMaO~Ue+s1`d~U?ZSkGE`<=V`cBlt>z;-f>Wzc8oSMh4Sc1Vxv`WXi*E0dwpc^e47ti3pu(bK>{53)V_%-BdAfON&5&PsB#WxaeyE9veXH&TbS~>=XrnpZwoV&^ZvQBVf^4S1_GxC*b2UK--eRy08=G-<)KcoOXq7gVQZ)%<Pg}}fOTl>26Lpnr8TLz>dWQ6?R3X`PX?16}QOl;QnWyyB9&K=@7TAS*M{Cj9MN3(4DUFu0VfQv$%2rF+#_tC1m072U4ccr#f0G_=f$TYX>m7r-%+`ZYw|bkMM-kpNqlIqR`j9ps(PqgVE79f}ZLWumQG@E~fkGcpDPbK1?vA9av!UK4XkKoN6`b$M#r*L>-`Bv;R#&C+8lnvE5*dOJMM(}xvbJ<gxvQE%SM|qkW0SM8qn>$f2JOpuT{4rchZ`f2qj-Iv2BJ9+i`DviA4XE`>EY`AnTj?5wg?mPodKanHs6yy5Ax9BqaxDN1J0zKefndk^*-J8G5ee^aPGMms|>5af#wnc=)&U+oouWcqBNx#UL9Pp@%XNHAAIr2s3_}!rA+YSa)IldyM#+;*n<7acAhB7jb8FvbXe&VW0u3hM}L7rABhHni{b|(6uGEQj%?AyNs=B|r@<*$f^d?gQeET-yd#zRU@`cT>t4W*x=s`b?sKagcqTb7xnGAEUONGooDi0#vZDjD&qYEx?KU0{kL2dephb3Wy+<1w7_1Md@|WmS<`_pGoUI#W_`|0p*`p+nG+f5*B1ahYK4(*J2SuVNc#w@vg0SE8v#}zlsMp7;LheJoa74^1xGIObNgwLMkqEsL0KM6?89-lsl%^SLx{YC&ZV#EL&o;p*$2}|L?N0@Jg9ht_Epf#a8}l_1Y~mn)ip8X8#5Z`72HImx?X3V)Gkshw$x{UT7?0Z=fw@$KJDCYda$`Q1@5-(cose-yF&!KlH5Qrj<_MT_BzsPkJtGKc$CX96f>K?FMrMi^;^U)Wqo$)toHUWi!A*P(Nj&Su4?HE5l<c0rvZQw%R6UAHRoMq8`#3&+Lf=+o&m=9$v~0Tmo+2tWd5<3rvS`7va3Op)3TTNDj0D=lOjm^VD6?e+tI7ZsD=1ij!}U=Z9w^<Uv&&pex<7DCqEkHMl|&&0w%AgNoWX*vp7jjYq(yShV8<dNSNk0|hNVMe7%CQgp-h46TZ$?8grF{wJVX-;)peesaEXVG@?AO+LM(>MDI`%o#7pE+Ug9b~cS%;bFn_>Sk*5cz#G`F^HJ)QGPD_hC2K-dY?H^ygdiCPp%GAZ%i}$W}w3Yh3$0eMF2d^=zkLKsm!rY~WTrNLXT*&9<i<iv;q7#w73T<>vir5^Sj-W<xqNg_^-r2w#5$JI_Yea#I6<a2yRW82l5|{HjsqdN4yjRG6RStbLAM~W;<gkpV<m}L&ocS1xy5S=*$9>K(<uB~r<sfesh*tZ4vC#gGm}mPh(s+3dbnyfUce4oP^JtE2nf!8)<*65L9IEA0j+WW}!gOu)#&b%59H8875$XrwK%aLB^z6<8<PXG-G)b1>BpXM3$%c?}Bt2m}^T+lAiHXjN4aZ~a3^DaSVN7=g?t6^@M^XW=^#9%fj=}|~Mu#sv?u%DqZ8sWUM~0>K0G5srLG=(Mn(hsPf`vK=8$Z+LmxQEJHz%poF|g_5lYxcmz#j{QezMSGf&N;Mlnz#F?}6et8=C2Y<*=#V<I7*b_A-j|;>%hTJHS0<95vwJV=9Cs_`qYV{SSpOz_DLx^CxXqD31L>j|%kYcX~t{d=BO25rekN1lEc<G*1p`GMYnZZh`)LOM9D55zMB9DXLmA<80TSi{h&niWsO2AwmV^MHq%uSjYXsB5XsHlvV)|u$%^%?l^3TJ~knWT-qVyUhvJ9jDVdF5->6|goGIZ0W#T5%4FqxY1(@kz;WDg#9!(X@j35}03q8FT_d!<S8OA+eo%NLWR`dqEHTUoeTLY__aA+Jx6t+XAN_r&a4^DutTT#Byr<)mW<PHklfNMb1@yqArRC)-k~hjkTQLk<Qi4tmJ(;IdA_#_kDwd~6?vB45VxCV1`19Sc8s~mo9scl|#RVFnB0njd3{YTIs&bCE#GS{5&^M5x1xOfA>VJ{pNIm}R*PZo*1_!lGxg-QpY?wuY((^qA4wl@Xj}0DN?w{lUmdn8oJ80^B4)Py|yapE')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_concatenate_tuple(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
