
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import digit_distance_nums as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|$_O^94Y5bihQ&d<g;n`CEW)QP$=?yTav5!b{8cQV<{fSx3Yh)9Sc!ZsQReN=<V)l(E)JPLvk51L30o0}(%Vnl<tfaI8`-ZUV1So^DfHLv>TftQ}2?{#%`)mLBDyZMn)YQBE6W<T-_3%<?Q3_fTXF}fSeAwu&8(56J+#iBAo0hnz9)!pl_HudH8-<B=f2fAIN&o0`%ZD+X!JNF3m?YdolpLuOhTbbgSop|O+Y2mvME-Jls>&}El55xXU#p!ggfBN<FnbHS-CCk%5_egYbq@#56>kQ~3(EH`B6&@)pckss(axVbg{qxPt?tKX8yu8<4cIlq_^p%CvSGLoS%R6tMJ*z)IZJ&M-C+(BA4#N*PW6>qpIw;Z3oLx3&=?*Yu`r-YH*qI*o&Iy!~tZ&pdo@aC+%#A+&MGJcon7k+V;)j`ZmXW7iMwX7GN0?8|Xm79d%JeGkYxV<uG_<T=`lq2d?hi*kFU(LhrttWpL|?W6(qFdd+<p|R3m@8ZkN&$iiMm^KoX=!=O71<k@rly!+r^%{60$JAhDZK(6@plqf!w=k>m}bSqTyB7q=++s{O&Ls`GhKOG?M5lFR3_Fb#1+|yWh4&w6uK0KC>_6o{M((k2)-%tn&vYii7o`+SoU<<9}z_{ZpklrY81QptUN?1F?4yMmxV3{|p^E3L~ZmS2mPcb0{uj9*fScS9yhKm`0f?pYv^zM?}(BNfa=Za*~-KG?j(r4^^U6A|n|RR}+kKG^k!4iTLwQ)s2SXeZ5#sLt7y*slEDVD=YdJr!6sx%dpRD5p&kWjrz=C@4l=6q&)Y@{B9F_DZlITTr`TJTO?uycbU%+j(j%C{zz5iXxfT>q4<eNws}dOix$K=!U1_l?rktJnOBmNBrAosBrKCIog-aJpu2?6b<VZl|B5)D0eVKFJJ5Hg=F-e@O8ZqSU1jux<J=3g@47OUq|cBl)~g83zgJ~6Vhw+fY0F;8-a#_KK1V%EpRj?TCFvDqAESt^P*TzJ5<O;{D0k90R+RmM8<bzKXLUuD#pfbNUUfesZ&c^AlIJ3M91SEOe_WzhXUB6zg3l;OMu{6Qgq7muNb=cb@LPw*ULCg~=4f<6%laoVv2}r7@M2{fRiTsSByJ=p2ck0bIcCleOpugU-o(Ze6K#7gs;B7+4WKLYz2i(m<LQ`7<5`eKjQn*kc9?b@8}bK$?w9B=R8@~j*X+?=*Ys3%EK`hnS`XrTL9pi&XP%DuR#z2T1a&nZt8s1S2jpJLb)!VR`HDoGmg<gQ)tB|bTB$ZMO0{{+)n;sYlFjp888e+_#gg1hHS$+hW<zq--B->7o@JVW3ns^rBu$ucmAe}4r5=Z&(xUXfa8#nCuEl!`&HPVE6k+1J9)%2|=L?l{(eP$qQjDv!71>|KjfU<<aj!WcYBSCe6vLanKZ{Vw4bLl@or=jSjuqTx)=}s6-X511l|S=)^+c0ZU1abriLQvZm{>oXTwzHRGGtb&_)Hlr_)O=1BhgKv+i@0%8?vV_2~@lhh_6XILy^r`OSc5KWB;jF79Q@3vWbS|)rF`3cd~N!TMzv=KeB6#u7ynC*`BgF5wb{MYL#8s+e`2BqH6p~2Sw=3@nYdK@#H_lO8Zg')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_digit_distance_nums(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    assert out in expected
