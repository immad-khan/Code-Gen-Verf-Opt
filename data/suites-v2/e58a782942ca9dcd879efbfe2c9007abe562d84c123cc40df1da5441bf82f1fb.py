
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sum_to_n as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${69ZA_JA7{`GF9Ny$0kRd1?5h)N65iJP?c{7tDQWQ`QiCNvVM4wqUbFIw}wn3|{<x9<)qgv~ADY9A1KGoI-$^#-Ap;jh7_OjmQ){E8opLTP8_2pvx?(6zr|NFY1`+3gT%TZBLg`TnK&>vU9i3x=UOX3x-BS}`MA;}E|6O0DASLD465Q(}TR5?C{SnB8>H;KfnFoQ%@?xQ4`3PU8*)xDm6%0&K%1z9DMmmDGHa>$*@?DIx)QWXr9<K#JuBu(K-?n}FH;+T^y`A+)TATp2!lA&;dRUOL7m<kdQ*$!eR<hl4IcwQ)65{Ig(3J2*>=G+PPnx=4#Btapc<aQ~KCV`ZTbg|d<BAMLjdXaYSv{7U$ChuyXrkGXjB7gfp(iPsIpDEhP9V9ub+65hRN%N_H0rR<8I5r+t%SAROU_LSbzXgt_Vfv8ct`vES(`XZUg`RH_sbsGuA`gR@Z{)CZf5f4=D6;EWc-AJ(`<R%c^D_H5v2`N9rh>GJG}6y)B6ak<SY(hVxJYC_$y$*^RBjPjL2{=^VhTuYc>J8$Op&AXTp{uf=hGz83LW#crm^p7Ok;uYC%nrmME*=f)mN%I+JmZFg|D#J9FY%WK<*NGjk_onIlx}?MIIn22p=PLszv<Vd!<N$7Y;AT;g5UZ@FwAM4|2X#PH-=BnuUL(!xTLZkMkC+QO?g(KyDOCfwG&ZFppJLVN-DE=#AubFlV)LUZnCek;B~Ad3jEIBI4Qc+6y#UwN#0l*sEUTdCbt!RX53;^K6kvIOjT%BA)v>bziU>w@Kd|bL~~kFx;yfRc@!qNxo_GL{_s`gUB&dIr>oj_p5i0NNGC!RM+^T9@JOQU)aAU7(L1Tp_zsGGfwHE9g+N@+=PF5PxQHMdm_rCTI_E}ud^bXH-MZL8E*qQBhtGbesXQ!=F)Wb9kzV~{vXiS<k<Y*8!whe^4$?FdeO_ww3!Qi9xC5p`L^a+;O<;49^o^2N~Ek6nnCO8c-J6Z&9Iu&w*CTFrpiwH!hO$i+Our_yBXE=mTmd@xg*qBZgn<p8KTZ9>!+;hFZx+#^AG3mM7~>WAIZtg5v$-0q;7{oo^>)@-oz;tX>l(VYHY8*c|XzHQp-1WwbH}q;lXr3;k5NIzB`v5YOTVhZeI%&O0>8HH__DD%%ZXqW)^C(gJ(J{5?F`YN?Tjtub}^v*45?O5BTJdg%2tK%`Zf*f|%KMdRJQlJl|2P*`G6?JDqOxKT7(T=YGcK_f}Lf|1-<8=Dfvo&$l|+J0D`-D|+WlypFffr&eKQ{2?ef`e|!=)?#--k>f4cU6$?grWv5yL96-L{k?Sct-24rjqYb{=H|90?8_YwU;R#WzguJ#-tea0o>%vdMx3>2u>9EKE#%*+`-vmy{=G-P+y+AAABQP`IR')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sum_to_n(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
