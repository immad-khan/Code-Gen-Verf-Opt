
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import max_sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~FaxpEUh5M5;1mL($zgG3dFv=WzXz!dieN(gY|z=1O|ihxMLMpW?!d={TT>MxkTKs_p^x2L;jXQU-*ZSBs!>ElfwtLyJsmYwWe-&p;8Iamn;S7rd>Er^#OW+1+SI0SJ7!Y=;366gP3--A1sAQm7dAdW%Y0nr8Vr@FoacUmBJK=eTjL5x7$1@UktN~_GT>YIR7f)=GkwLtqItO~mz+VFG?0?<mk&BrQ6k6@IbZ8-&zg8+-mxf2wqd{hNGOa>Y|AXsAFSJ4iFXo524jcirA9xtju{d%jqwUFy2Pn*X*Vz@V(fHcoDm1QC>0wFotj2tZiV;UJ0Zsdk&Gxx@8nJ`@^B8;@_&RAeE==tV^F(;XLAg1n0vJ^1}zROJJ-b^|bGq>(k=EWqE7j`i@<^y+oE`&4LW%Mj~#Ko8f!)c!Qe%n+*jO4p2<ghV@R75Cwh7Gq0K4vx-4g*hC5?4O4I5%iBF;}fT^Ll*&*SuoZx2RfbhAA{v&lqI7f?W#vIm%`!Mi_RbcB|D^E&U`DNQ@pijAFAm^AM|)3=`3Yc=|u}&6&QpH``(2)`j<)vkftV5y69}h7cerRTgduIpZDoQfhHZ>ef70oXS9I6<3|YkC(@{oW6-EUf^4KA$vE;zL05?`Y>UGvMVzsB1{(iUY(0ot3o+P%Cl%tY@WSjklQ515z`XQ&FgU~r1?+<x<xT^x7{{5(q8dIDMdyqHB$k1k%{fu)}2|XJ&T?5tXE0f-Vvyyodt8h`ewuc7QvMnBaDYDc`J6XBgZzJq1CKL$f2gkZpd%zrwdsb>$gJF!%HL=0cEE2DyJHSCaxZRruJ%*p9z_~o=Qqas(ZMP?AMr{pjJWAcsm7muFmZPfmY!;By~pe#!B@lxlw`Ee035}>TG!wVoR@Ab;pclYD_(sb+y2fwgA&jeV1kCvY*uxLl292kco$-6^y)9Vd>T_8MmbLgnd9tdNR*sKQ}Qh!iUf+{|I<pq89<&toEZrpKhNt;f2OL_0x}9C?^6WKV;r?mYVe&{N8|9WQVp5mmjb6skd-Tl&Kd-jEF?F$H;?xNcv($f{a9$60zz{=Q+b`SGWhtg&<q;m3d|&U`Uxs`HUCAE}Tt=3}YFLi<DbQ-ru^yq3@LnC#mJx$4v|WKhmOVh31`zN~Ai<-s8Du>%u!`QSdr`wLZl5us;J-tN&AHz4$nb={US%tTM#DL2`qdw<D%9G}j7}79-5X>Vh^CbEQ8{l0r<np?#-9LhAIWhC?grkw+>+aMk~WRQp22?Ko$L8!WrS52l9~ru5G%e*t3#h>i')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_max_sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
