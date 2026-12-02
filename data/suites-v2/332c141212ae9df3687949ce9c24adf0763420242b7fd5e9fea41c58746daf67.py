
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sum_range_list as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~Fa%Wl*#6iqv?q?tBD>0~rRd6iC~6_ipW!~&3zP<IHB5U*}nu$cuc{0sa5-^R9I;2!`4f?=*lzK&xj@vECdGjWcu@4db+&b~xZwBI^wE&e&}FMzHBtN?TXx&Sc%ETL_H1YivyT>xQA`us1#UR++lNs*TTFM&q_9HfKmdjPNlN%-dkc}bstL17&o1m(?8-n}9(tfK$s^EsUZM7YDM%qup`<Xz#BW<^R6VfF*q{w#px_&F161nai|#sF8~w;WabA?TTN{u_N!7Lfj3$Ts^00uGU=gKT{ibrXePZ?}s?Yq&{EqqjDmY8?Q!p*y&a3Gq&0YssHyC=ol_E{b&l;36(&Y^Mqvg9(?L-U2uVcm!|)@DkpF3)4@M(6iesC6$ru@N=`u$PVg(Imex%SnIM)(dF$7+r{5D%Z7E3vdteQ<uMl~V>B_k@a#9d7@=w}as3wj_(6jy2q=Xd0^9{S0=UObL5^|5HeVvMnI1AVIjMte8M5Uy*0ncmir=zp`&<#V`L-=D$rNA@-?kJ{9esttP$9|#NEA?c2sW|wsF^(FkKuTQR@++hEdA2&Di`cLuwi2$rQz7kVd8VLbFMg1Dtn`;OHOP2(k3sFeSiae+taeShE|s4Ue{Q+WRz`<Q4-V$tNHFL%Cirx!y5PVu3>~hLl~utYTONF;)Fl?s<Dqk#QZNwjV4}`Yg|XXV5eV?f|nygOA>i3>p}2Vx+JTYo|ZYZY7`s?_$b`^Va*|Z0uFn;8TseY9tSs5WL2Vy%J5aBixaH4v5(;Fi@?bg>ls-}=#7@LRTdRheHgo%ffb596nR`E-w5JU9VAe9NU98_^ZXHt!<M`^B1%x*W{KP0)iZ>Vkwn{#jwnl1vVx<Dg(t;|O9tE_(eL1xdt&?|1luZKLO=Rhyn}3JV(BCr8y%9t6urj1X)8rDorw)Y1bq`g%C25Y?<6KNgWAOi@*shXzKu+-(70-^=IlnVMP)YyZ7nMy_ZBpus0lt+xUT&ygjGl1m4oXlEQ2!ZNmMRb?R~ZGTKP0OIseup8;bFfS?;MP>TuVos&0q4sy-1)-BIZ5qFMo^v>GAMt2JJ>Wk|$etLzd6>163Oje{rC`fh;a7QIVA%ZRx8wJg3@ODC>NFDhS`4Lq7b${19MpUTjU$`QkK&?06mb<x+mZ$|ZL`X19U+C(;4-F0=$!5vwvN+Q-d1)bP<hM2?Oh`g#fc1)HnrV5e$$hTrz$INrsY@QT}WQ)^hT8nEBd0cf;5&AwWY)3XKi;+!@SQ{1AwY&0SiF)rHP0U*Sp9+z#V7IN+!`zutB$Doo<AfW-mOR_=DbQGL@ohyLf9&TjG1u>T=u*6$L|)ZVMQ5J*iYnR);fnepiCuiJXi$A}k2t1EsSA(>{W$)owtQU20T~wk@_-BlbU3qU_-wn>`pKZMbInD!OXfmB2MU|x5J60F{sVe3&YJ')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sum_range_list(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
