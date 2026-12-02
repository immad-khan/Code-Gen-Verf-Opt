
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import volume_cube as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$`g^dpOit7{_NcQ*LSP+H#o)u{Fv@(pskTLvA5tu-gu?gTuBPij7@X52ffj%g7}$qtde~Hd?y4jcXX$9>j=AR4%EB6tT^ocAuQz{BdTU^LgI)e1Grz{=R4W!zdKW`X&8T^fk8R!=i&0$B#P-9~MRO4*kQDK-z(n|2{P0{~yGc#3B)2*Vt#VV*$YAX~(Nu7%MS}Z!^x_baWQLkRTIE(0x@*vYP51u+-!LUYROXnE<OXQGK;1Ny?J}*i&P0o!j^dERszT)wizZATqGQqojF=M6OV*ZG#RVQaoSjHqRxI&dn9JQW>3q8~F`+mI4dXImX#RZvj%BxZSnShDK5yTEq5cM6V#AfCcqqxH~b4;+x%z9e)X+1+}+_U-J^5<9j%a(50g4h$u46Z4RXBSZ|xPa;rl%*e$HQrYl&Ei4Tw4EZOlMK=b6RNjD=MOgP0>E>1tp04R@h-;`;(1d~X^+UFe=qX2I2zS*srIDi#AN%TlR?Wjb+be>PEC>7us^|t;)eBCzyuB8t(Ss2nW>F@@Rr{+*~j#79>`frh{(-fZ*9Oym?;N|sRrNg|@#dF3C&=P(un=~0C3cL7OC)Eg8loY(vQR0fT6qV{t)YQKPFw9S$dcjf|lge9O(V_t{fTuhJ=X7al_&KhNUewRuMllWk*QIj|Qq0QSs^iSB<^a^FdT1~AUV+J=oi43%J(Yl|nbhT%Y78;Sl$}=kHHAVzjp!<7cY!`8E)SwxTxQV(@=vgyKOWV?<bAoj|HB`i0Vob$aA?x#!`glqH5wTeJO%K3x~$kdzXy{rO$YuuP1I#`f@$3ErGm2^581M;@WL>F*#XHicCHx5?0BlpYcoatzvwWTZ79*kF`kW;3VCDYXws|f+eRMR;+Qr55n0!YngOIrxx<?zahN>v*iiq+0GgQ=uH%^1UK-9;aRTfP)p!TsT@!gk$}V+GzDYk?Y&6gbAafUc^4aa*aki=58`G)x>H$=wu}zP0_F?iywj;;d2K6U@kB8stLy9=t615iPoI<2vg<ZHmtCcjh^=}jlx7_Fju>J2(80|4vaki~Px%8jI(OWnjG&*`Og!C3V_9n4Mub{dG6r4EJT1%?iejS4dmtS51Sk6Cq=ZWMsCa3MRTBql`02Cg+_Oq(05R)=9%ZzO9G=P%$YMyf30w(!)FKp~xm<Q0<Zv5N2u+OoA0as4qgP1V@>Aj=Hblpcd#`8I&oE57`!2PMcMICuIB-Jj0+ww3}op*II`!+QtOyuJ;wHYF$dM<)8KQc6fv+WZ!p43}~W|T|&O}pM<4USnbleuQOq3W#75H@$}ld4k`pCInYS0-SKpHB1_`|L1D{LVK(|EJgJ&03o*vcE{dq&?2zuh_lF2R3I2ON0tbG5K0?&0ujeQcxD$6IB{*fJxQo>QRTQkpjl2kJZ>_t1zJ)8@)eX>I0x?`V!~i3&U+6344r6zBi0L{i~y>>I7VHV+cpKc;gHW_NB4v0#x6a6i4ypNL=5s)gL^@VGk)wVEZ34+E<Y85!1e3JNb}&uf^GirB{TU*M4bYU!H{-&VR1@PX(s})TJI58qdUpg~_8eEx(<0Dge+jK~3|dgo3k)OS(7nx{#*X+qqL|U8J6O-VMFbuYwf#`{`?Ft?S1mE%Q$+t;ul!yKLnB37-sOa%RqzU8sv3%jT4^#AZefEBJADM|r9*@{5s>^?#eMBi)RW853#h45~P@L{gPhL8`daonN~wk^^As$%&hs7|X?q!`D)-=q0re!0L&mpJg4th81iO3w`_Yk(V_c9P3Q0C3#tBX1tkF#tQ)dI?!JJbYcP%ow%=b``Xd15YX!?2R5WzLAG+r%i93;a&Kl~ipeEXFK-2(jS@Jc=Sd3y`AV}S|Kp7WuhUXP-W=$b{@`gK$(x_|-03OaxtxH7|1kMRd}mB9i`~0DwNU4p6H`~T`B-Bz#AH-l>Qg||)M7ZO%w%Gs9eK0l$Wn9;i&kNy=R`V({bfvvelqH*c4*35kFBJhhHosR_}x_@U}Jf_TiEn=(rlI)zR%c&T;Y6Tj3;a2GfZZLuBP{oAkPd5-zKd*&%@am&Yf;^#^`^8x3b_2EyW$jw9s<wt%p<zI1r+}s_uvrCP|YcoN_wSW^rh+DJ**sXRB4O5!@(PM!@fD7ref!x56<a&UPItw%!D6ICo&PbV$c`k>sTxeA4QUNYKinIj$B1lQUg`dCA_s078y(L%<y)JUiya9H*_ONZY%B*i$_c2Yk+9j$YX;2f69J8_utX5(==kXLd@Fw8CNVZ2!gBVTBCj&Hn=Mxy3C')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_volume_cube(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
