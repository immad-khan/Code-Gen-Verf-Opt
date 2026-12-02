
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import bell_Number as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${TedsvcZ8&?sOlPCy+f{G_V4uXmzq9`b$fG0prL-7Q70!2I^iLLY6>guo#tGNzahn20`s#WW&Ei3(6tF5iAWv#YOvy~m!aciINuIuIHyY|n`bv^g*{yq2Uxu54{qTR>GhXtGPo&K5hn-+FJD8LmMAmH9B{(!)Fub`$yOTbBAXeD%7v;)Aqc19;#;-!fMG>B=@NKj;a*_S-yW-1BNCIedZv}lm+AjxCW2=fAyV^0Ofm0v^ag6BZECIA;cE$$m*@r7X<Bq4}BrSGsFrEgG5r5Wj4@$IVj8xPJnmuYsL8Zr_3Da4c)<r^cbbK=;oejXMi;P?7+uSjU1ck?tX-ClW!aDSJV?@^%krt-d}ORB8S%?$SSXrn=`Ix(sJU?95rWm^{3qXmL$*-?#x*qXr@9NA9Et%PNf4A>dxLS?G+XpdO%E_PJ>n?l1z4d9y|_djV2iZ@D`d~(l(7#n9vU0UE_!2rAlRSv}40Ps?##qs`$tl@ymGLeg|xLL4~vBNczcf9bsmOkQv!rKY^VlT$-(ytDG8T**Kx=)b3K2<Z*!%+@!07b;v)C5;dTjzPYD#%J`V@MUPCG<{CObzRH@>vbhb*-Ypo-iwu;jt8e6%-_Wjs9HxP_0UE(<(Zy1cdrO$qj(KECY9#8y$d>;Bq_LStsbr)lOEln$(HN)mgVoRlKf@W2E%~XE?#krBI#;fF;nDZ}eh`BBE!#5zOZn=4rucN4dPorIbG7@ns8WXypD@SnL?Rh4WW^Qwu$8k(Ff3#1K0dWKTt@<rV%!$S*CxLYx+h`FC@_YkM3qW}RynRer2i!4rk8X@|(GX3ZJ=wP~0u3ua}#jvF>XG3h3Ky-!6TP#I3J*9sO`A)em?#X<#k15OtsI0nbJ=LxTdf;xqr@6AR8PgF@m%iuC8)}yiiv(LBr)^ZP)1Y##>jo1qGY=|Wc)QE>N8gQMr{5={ns9|-@X5Dej5qLBappQ!oRY|y{(Zru1|AT<N2W}YAo)r^-226I6g{E}BJ;}?+cZeUj?hG9$_{;YJausqocD}tnV~V;<J*E0glB!+hbG}Yu`5v>J%&rQCJgo=2xV}waQe3?@dpYJ@NMT$-^zFv(^c6!Kql(N+y<|sKP1+`ObZ&}ysJXmrU6dn-5A$%8f<1<DJZM=W?yeHHKMYxtqHq*33z~crIP`t?iPlAoH;w&~Jw&t<2kjmV_L#gtSC53&1AurtU|w}GgYkZ?W73|wKONfLT`fk*3Ula~_oh!qgD`&P^<q}W2K@tPVM-wGA^CUZq`8EN(_&-a@p%em5)bZ(qu!vopcw@Wl*zBWJAn=$0Y|j9b%YOmGupPmhnQYdiUQW_MYYUSuK&}|AJWBuwi^aEYZu~{Sr7Wn!-YV-1ei^xdhZqsS`-<2kqDHn??c9z<T|7e0sS5ck&`sgdLgh51oaUfQT4sFh;S)Y5ss)mojuEj=eV5o=va8Yvs@!ZKd**CR&n5NTa*znt>mmk50~a+F&@1RJe@r?$9s|VzU))Tao7^XQB7TC3mo6xmw#8SLT-#WoJffuu9g)1m^uz|r+|~`!ptO}kw%dlUj0MYHq6ev$-HF8RG=pZ1^@?))xUYl$Rn<o(V9{R=}jLZ?lLY%u8D#&Z4UsCpJxvtXshFV+imT_7N2y#q|l>p4Lz!=FF2X&b<>4|Rr&;>Fv4vd1RK&B!QQ9Ccqt-5I#LibWq3;vkaC~Gue}nwl#>*9q_;7s+_om^HvTqpxW(x##7xn|A}ZvYKUhu=s}f)Z%5_LmVP0KIaHW~Il1l}96fVr(j?eO@m@&c`{4^Y*ZH;FJO#&mR9k|{@NL`7|zO{|VoS$bkmfdEs<IN%uDi1&bM~35@P?0tBaG$OFFtdSDsXmg1?M_Td7p)ZzQtXUvP*-OF7Qi@EX<?b$8G|u7aTNoy)(5TU^<&m&xi_<QP$d6;lN5oyg(o}-v-j1d1T{I}>eyxY4$d~rY-0)%#_MHnO8g^tc~%8v^-o=aF;}S??CGVfcBy*|8Gl%Ub$=(eDqw@>A`s<_nr-guczNkT)}DkHY;oOY?w^S)h(Qc`{R~DY3G{{jq_*MK5zXlw6Xlv|kN(VHBf^7C13MwJsgy!9%xk|;_GzAryqRfo9;^8TJ`A0FIheh!jE`W$Ev>!E_?02MF=f)Wq%p2ka-*QY^liiibQI)A9T>^FNFNOY_IA&hyh~{^`CubTOWKx7#zKe;n*VHNaTd-b&bufYbp&RQN>zeyhCB=<00VH5u0q$>zeFvG{3ZowdX%F<UQRC4FbZg4CUlM?qPK|iRs)RchHjQ(&`!%e#~nzU-}7_an{}&2E9;XP6TR<A*VLQ{e=UBu@m9qjS?{$Nph-Lv^cdrRpH!xt8}cGl78QwqRK66CDs~6ah3yG4_>%ZtkzWmNagQ)0C_#B5-<0h&)zZOy4*R~--0a3w?n_?9`#ApQz~#!!G#d*R=|Nh+i9FIayX0WdQ#6e~>U46i$lc1jdQlrS@(j{#>xpO>L=r;#$F(mUy?)ftB<bc_i}pjVHPgf61N7bh-N8KYG^|WNQCvj4V%dZWZdgE<MfLfnLZ~DVRUOK)?$+9R?vj_(vXhVUE|_bej4%KcFgu*}pH?Lo(Zb7#>r=ik1VVkG0=xW5$~Y>m_N4i#!O5@GnF=x5=e_%UL(O|Qj_5Dq4#?-Qp9FZU3cyo7F!-h3UGN__EfD9EoiRt1f}719w!FY)4UV`+>8zn!kjEmhukWU=?z)4&suE$e{y2DK_`CHTakQK%q1O$f0Qu3T*K}CLlgNp%14V&8oA{SFJMbuOY+G6BcD`>>H_hv%8xO{MuaupPZyKMmM)Yvz`2?@(wg3p=G4#svwf<HVyQxx3l_)vpK%a&k7Arhl^Emf;LV-GiG6ip)g>XI~Z*Vrc-&bLnb+!G`+ekqWQzF0wJnR?pB3!%cUpem8=LcP}{?Zi=Vf5fFVu+X*6>KX*nHzqf{kQcB^4EMyt;Y7mmKBMJxk>#htEMViAKiX7Lj_GlE?8Z2%x=3{7XjO)SS~5(l#8<|UiVlHfC3&{g@sN>S_N;AjQt|!e!&9yNbQJXV6eUAn}%Zak(lkat<`19FIC;*BZy1&zd_R@0nFGAO_O0W?W)0CCnH@;#zRw)|F7<pfpbJ^os3@0`%@9%w}R@3I>k89k;77=BbACQ9bYW+$~qg&)lW%M?eFoS=6TAs3PcBUXam%ROwf~8Jp|5m#Cj96Dp2SUvv3{+3uHMG#O(9Q9mXZ1&gpmpOM}-=91wG6rX|3KO~P5EZ}VxbYfD#9JeXFn2W~sRQ)03{awn2Qq-j>^;Ny;defmHTJE!Dlldf=mI<jVQ`}yd_36wf*@d%eP#IRyR-bU?%e9i|maZHVGHc75FkN54QJ`NmL-pD&iIU~%c<j`KF?Wo)!_E^+{^GRNJGs;|-iTcEf^DC9jpkkt)_a9Pj4ZY{vRMmwa<sDAiOPN;@Q@w~3R=%6M0D3>?0t~=cvAV0r{l3wVw5w*I^LH58f#)d04(k@_r))CDM$ao_vKs7=bXsOda^NW{%VCr`u^R3I^ZwMcL!o8d4j#6m<0z)e9@VQcmZqZ<TMb@cd70puy<=c9uBRWbejrcFKd)UF7i`!@3L)jPW(<0;ZD3{-3wbIH+1gvwGMdPf5E^{@4-zi6zERYaLY@KdeJf%K;d(fMxz`mMG9SK_FjvsVU%{3!##22^6#x_Pd4Xy)7RSw)Yx$eIvh?SGB3Vk_NH{LwV$@xun-b7}k8-{2%*<pIL;efiYj&u?+hdK4SAE<XE?g^j*GpqBD%Ytr_Gj__vE{Ibvu2CfuDGzYEU)g#0dw2kd8_zP;7fQkb-q7w)=~Tzl}ptp8?t5gI~ogwuLQkBGB%M#wpW55xw{)K!H#1X*sa3(mZhf8JC<fIi(a34f}Y2<W;k=5nH`Wd@P9}<@JGO3>eLJiLf{NGZqvi<gZ4hkQU2@j`ORa(_UMR?(Dq;DI@v<nXiu#y#(htSt9&pJKt5N|Y{NiYRlraMJlW|Vla-&bx${NT3Pc#^sd2S&Iew}nEOe{(p6fN^ji&voWs#WfAInUY4QR#x07$RShy')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_bell_Number(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
