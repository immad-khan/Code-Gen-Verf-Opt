
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_char_long as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Q(&5ImG6raiV%=CP0cC(w9ATbsq1S2e{D}px<23a&3SkYt%q3mg9CYel!?n)0SPaXvEAb1cDB7%7JAKLsUjR)(q>s57+)3eh95tiMg-s|^WzxQ6fm^K=Xw{~7M*&q7q7qbv2A$k&}A^HXfj}eJbLgElV8G4+dEg7iCIjF~3Xj?Me)<Q0wOy^_taS$OqAEDDQm<%uQbB~`>k00c`*G?wv5KqzK+3XpLBRoR)qj`wllj=H(Og&Dg9%rB)=g<<)8bkKGkqi9nbTUm4`@tv;<L77=F<Y2{+@!^nOwc?+izpr?h)gg+I1Ul}!<{1N7zGm?<A8*5B0fAC_JrYFCiS>H>hW{ovT%lrq%9$kdR!uH30bsfM9FWog_-0Y@_)xZFg+8(<arOApEZwd7cZoteQ>XW&&*NRZQ-HgJAvL$lVQJ#|GpNkLm))!NDQE0Cl>ja((Qfd)!p-DlC#y9&2BF5KQh|IvE{}gbmPu4H^#MAWJifSUr7oEY5Xg&BzKuLu@J=-N``CDyB<@k3Q16@uMcvTU3J3k(p-ITX6ir1B$PU?LnAIR-JphoL>Y1eGPM^`k|zK`N+*S+Hz3JmR}$ZZu5~QGT9#AUAT_~MHs6FFe^u#9ZtFs}rRcS<<8?REMK5nbFCW?b^;Wv0T{wPFRJidipcidTxp$8pWyf20@32JU*8Iy<mB_pv!My&xm4+gOs>@hcgBEw<O5IJWqpYRf+}yg_KkF#mZqe%HR3s#N7805=cOdUwn5D0)WNEfFkm)GdYopAbsdC`j`xct>Wa-lU06P6(OTen`!e9&VN_{Op_ivwnSp?S)tuc=!!W#2-2qyMPKkvRv+wWP^mXaw~q{5G&w63{P&Ac*m>gQ#FAJ;#~_~Q*G8TwCML*xGn0d+`kY%<^Wf#)wTjyhP<PQl!L+uEkM7<v8)JO>gb^~4z?jl56YF*43ccic^-;uutQ9PrngcGhnFog@Y*a2GmrztsGE!`a6EwdaUG?;=L`g&NhD1dxFi>+5q91y+=1Gx)O7N_{S{12?O#1#ZugYZ|1rvMCp$IuKi|fMPVT*FxG7@;AY684oidq>B;1Y$`u0LHAadY4z$X?38sq6I>~k>=f!D|6d-|qp=tVcSHl%6lFkbY)yu~K%u;5A3%hH04~W7A^Ek_VC8m)EyPo^gd_zPN!=w$3T@oY*Xgk}&K%p%SecJ4M15o}<_e$KH-b2WL|#OpQZa{w61<dLPa)SW%_SUHV|J{QRr25w+if72n0OILx+sI9dY<|?g)tayT(rjUEtT)<D|9&h*CRxC+2>Y{m=gV%`7I2=RXHQMs7NGIt6^dpxSchz^Aze##MxCV2f14+8Q;Ngd&HocR8EReM4xW_2q5^1usU7V`o#*e(Mv!_Y1MGs2P#(#2EM#_v6>9NhXH#>1xx|_ib5H?aeaG@4?!K7NAVx5F-}&q0h=G8sRxT``6$qqgyJxuwjWasWqqjy9uj|o`Ys!5+y~KvBFTced1MB$pP|g1G<4qi-3O@+Milb$y|-lp%q3ed>A%2~513fhGBoD=3d2*np;kaw4HAWMwYxTuUM`d7^!@=@+LI+)dv+5%5P;ju#K9owHuRg-S7(uEkgBGBxB4o-PTV1NrT(zN)JE5=#nK)t6@Nm)E>5vYl{kz4;tc-+_^dP!')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_char_long(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    assert set(out) == set(expected)
