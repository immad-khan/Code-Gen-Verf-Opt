
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import Find_Min_Length as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0oDJ#Sn^@ZI-aoEU!;hzJCcBB3BfO00;uvoGLRIYx?KBI0xr;c*a0<RnsDnsiA8`2{o}L6J~^Xpn$w_zM({L__sDK%zht=5}9p_hxT)clPbwy95{OcW-BAXJ=+-W@p}$n^6><sy(TU{#~oGfjwpNXP*t3e2N8V4FL3O;+^`L@ppCbuHRr2b@4L>3rhes<mgRgXpEz?H`gNDkVWJ0^+|5?<*I^y#(#2d`Og*`+HB~s;fNrREwJGz8;(uvs$t`(-<c4n4d5l`7H2#_b~NRf#Moc3!f`z_;q|%j7TNFu8<wPkmf5hvhE-g?m>My<3xc@LogLW8L<@?lA@{(bdS4wL9%j1&(=FEu{`xqA%%qyc>4zU}JbG*6@@6tmb7;;-6K?HDj~3@6bYc=jN-_O&>6iEa{$h6s$sq2HvOnuAbYZP$M}im|$iX9={zWTXQ!={@IreY?Rl!bLIrZ?f+v!Myzuo_4;nmNt43$nNl*^@^jQ-*z;qsC6UXFqf8dqyPqWph9cTNkjMp*OGR`t7=t_7QfKQ=TXV|wAgTPp^V1U2NU8fGJOHdJv))Wk$omvl8VG)`d21_oCse$38}?V6p2MYokj&&#C!tpu2~e}cD4)Qtjmnt(C(*CAcZRN(~NTwQ{O1W_mZ)QbaKVbHp@e>wR$xiDyN-%c-Fk3UHdD&0Zj>i(4vuFf-@sZ>Ezp|mJn=>&{I4na%zBZ0&-{Tzv*Kg~G}`^54mb?3FK9=jWB6Eu_7tkft;6C5NNqPiMbaO(O4r%qNHCOw|=oQ`=&u`TU@J;e#j{bEP*2hCxM!7w!Xq3PA60R3HGleFP^p7UbI#=Ui-OpFJJuwgzd$pr}@#gqDo4Xpl^oe<P|Ka6}|+<P<{d%yC>A#;Xo@!n6PC!)`9nry*%J=8p9K`KtYd)=}ElAq9YspIBTD?u#Ib~eE2*eSz(%fm_b*(&!62!O=M*pi^7mP!kfDo|b-bWi_v>jbI1A_uJyr?M)p=S{(q%d_wqJ-`+rQ2@u3(kW>hwQN)uhU=j&Zq`S<wlXF+-rm@g*fqggwk3G!AD0sbAI?)@E}e!@b-rcwM6hIy3g-BL`6$OHgVq?P_Kr~P!l<a$)3htCa5YnM`TQIVB*?2fG!z+nFf^$G3vWv(`(@niq|Fn?(@6z(=FnI>r~CoAggm?DLmxM&@>FQOad@IShd55VmgIL&7IR~J*`Xu(VasM4k^z}G_a2Lr-20XZrEoy88JQ*<dtucGOqeywx(eiKClzoXDA;wWBU)dvO&~0CB?M^?QDH|ify6EI1Yx%r+U!EFX-VXw02j;?6BPmMvsR^Rz=#S<J1c>w0fU$C9J5%xQ#0^YHx&~ak|8tr^xP|F-}rI);?S?B5`YTYG2=hDJwO*}tXlAQDpXL59SSX^WTGuzsK1BRrc@X|Ha!sR%ojt09zmtDs$#8-+^fw5=$0E))bUucO+ckm(^f+(slUeFKW!#)7&$fQbl>jYxwOBxx6PprO3Qdly|ub;vI=vaZ4_b`wl1kb;!~U;o{`z!F5H!IQ@Z7QLuUiAH#9}J;9ru(K4+Ws|D{E-Vi8NDLd@}vZ615oSd+Gv)Fbb_uN<m4j<q1LS^GgCVjwMuhz;~+sHt8w_Sq&@GbZH66){_0YHX-WmiCnsmIf~eOkf=tV3~>?ult}eFsbel0mSRxNT3&bd2}C;g8p13B2*T=T|PA3vcEXz61^xm<q?x}@8dOW-KzBa7ymf<FM2Wa#(+I7uF;~Oe#l0oVt{&uBx6wlk#96qO&4)<l&+SY0AbeNT{q#Dnv7J$yP|oBB!Junyh<kxxvGEt#EOd)QKoVQ#;72l8yQZh#pb;+;F+$8rPJT<K775Fyfa4H>$UacLFNgPL1*jI?pFNn{?_&U8wSa2_vA+F@pn5z*<g?F4r-^@&+LrG^Xutw`|G1O*8cf<P(62^3!P1#O<()+(|ZrzTiqN~*Vp2M%A0&+XJpMP*%@Cjf()@C_fP);?=j+%')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_Find_Min_Length(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
