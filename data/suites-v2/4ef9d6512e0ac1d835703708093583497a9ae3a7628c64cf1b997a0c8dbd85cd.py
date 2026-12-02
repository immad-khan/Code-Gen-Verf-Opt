
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_upper as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}qJTUQfF5QdXGYY;_5@p$YU@nMg*9)j;+GLUFUVlF^@V_}4>A;~7(%um&SvQJyp-7{U?Gl}A!!<m`%boW$!_0?C^{20#7&HWksF%P#%a_Ei5gZ?C0cN@)Gb;lo1eChU&dXvOXxw>7^qx(m_?g`wsE9Ig;`h9McfLkzW?dY%L6YtCES@-X+z4QKH_|Is3ad~xp^KCL&+kRgtx;wk2@`sO=y=txgsnKk;_YV#`pM&*xN}l5k*a06oCpq}#I!+CKHJoBDnDeN0)_upiW46VP2j|0{cf*|i@bV%DZ%XBNtlWe*h1y=d;vO=mT5q@X+QpVPzHs`d>`VLNa+HVPZnNc7ciB$6)o$d2d3VdK$FK72n4iGxTn+~+d_T_$ya>~CddKC`)^PZZRlRH0@s37pgKuo$V7=a9Rri2(-0g-K3|72qo#ol5OXv72dq3jWeYV4I*oVvW;h6C&Z^SOnJXYD7d}Bp^nuFOTnB8^?AKCi`Kd8d&L-wJ)S8p=D?>1Pg<ihOF9hkkVt%_~s*2RT*u2AbqtQLK&Dkeg4@zuDoTT;a%X+`3$xhJ4xZc6Ow@%$uK;Tqw1kHb*B!pYd{naH4F1~ji{LW3SeVzZ2K0-klp$TUy7wv2HCx|N$qIM?(udo0ZHxsWZ0&)H0PEYR4BBIaX(%hoJru9>U*borXOyc)HB)!-o#NpW%2;39Iy;$sX@#>-(al9uN8ZYF7IZAHJ!$XMf=jG_)%nGn%~8%9OP8hwK+coB@HApYQOev$$TfNPosX&9E<q+#6L>1_l<(B-M=^EQGb2*pn`C?iuJ<DHR7Ph<U1L`%`0B)~%vDaHPXJlKGgysZmj&2M_~fN=dNAo~MC_U#bc8DXOI%jP2^e3TweW92>cz|5X|Xkc^({XwjSAKFOG4WHZaq{vJdrGk*MQNI(!61<w+3Bm~;P(8X5dbCe83O@x`_>A6*A_~6<l3Fi!xL`cqDd&?4zodmy{+5&wo9A!I3B!_fuuVGjZWGbMcb2+GN?U;HCZdY_SS27*^+M<`2j3)HE(cpitVp39C{ZcgnkrOm1oVhC2s7>n)f|9UG`t@abimQ#Van;tK&70jRUI+<aD}MrF(I>YLsM6=4~lAnR<Q}1)d6KX0mb3b=6DQf0T=f`+sajO#s?#hpN1+50Hc%mX{e|GWZ?{c1WZv)la<KuW>>XOQ}Q|Jwmi{p>2Avv?Ut^usQ99O3E9u0?2D>pX#YC#M<$r|Y8<$=PTZ2|r=4qtynE8)Q3@$5(~}C15=ygL`OGzv!DntH*AvCl9LRd2xSJzN{i5TU83k5R)08T{=(uJIfqm3SOE0DVJ65wJ_1~G&?Yy~#8ex5Ua|<D&wP{H)mj~U(lA<sVbsb4$5-=!<3~Jk%ty)7PvsM3RG4f@&wvp7Z%G}FvnInlZrQ#*T2?lO>bO}aRES8mIAXY4XmCQ&is9viN&DMfywyLDtx?2nioA`r)ptgxWZ56r%oI_(tU#m`ABWX=m9k&{G_X{7<+|J@B!mNI7pM&hUph!Nq&qa2isD>{1m_eOg@PQ&#_SF=PjfVQw6ycp6fn-lgL9$|IJ?R3v1KI_Yb<7ih032}=;3GNXWQx3{N-sWIwKs+d6{A_Qh}w9p#c>hEu@F|rB~$HzzDuUS6OLx7DnQ(+9FPvURvXlJOWyezKGxvT-769A`a?*z1kjS?7jzmv;!~;y&QK`-q<SPdFbMiDxbM591B;Kaz{eZ3!f$HL5}f|E&U#ZTm!SSFPY5F}z6ipVX>hTPR;=&y<;i?m`=b8ekhK2KkOd9{Z*PFO*d1hnq(IC=U?%MeHe2jB8bnz2KRU!`vrZ}q-m_W95{lD`tnPkW;}dyBR(Ze0vH844v`LD;Di@H;YecAIK~RN*WNxB5D2z*Rs}-7>wJF>c^*M!GP=)5e%TnmHGK<M-g+<?AVRl+t;SBywOEbWZ{{W@(MLG')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_upper(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
