
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import volume_sphere as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$`(1dpy+X9>?WU%nWK|at-NNa?P!o$UI{-#*{c%_e{C$LrfIy&=EtHw#-VemYj8tYgZasuV~k5(QRDzq}W_)$wYG2s%;m;W}RoeUdQuWe~j1bdH=rO-}8LFpYQkgJWo<mQnFHcz7GAHCZQkL82y6R9eE3I{=cfPSnWu0HE^4Ii&r<}XJ4+ZLZ#I|3V`L4URG+UpZt}G^6Xgf`KKMsu8lvi*GSN-%U|6$)c{as7gy;4<IrDXO!<|{p0G?tT_2Im<E)Wi2c&_2n4y@9fi@dV+zByv5^uUZ%%URV?b_-;o`Fg2l6M+;m;|7+xnFx^cMLv@rvhK&whOi&a%8PNU%kDgU;CsEfD>Y$(^iZuoJsc2wEML8S^$3AccmlXz)?)x%<LX$XxOmeN2i3TU1uJyopPG3z@JsL88R47_#KDmijzKQZvapyAclO67KSq!DhpD-4%P)Q<Jrxn<71}@s<169ivC3BAfNUtdt@Ao$*InzNXuzw7L=EpnTncZSmWOZ_!7;~bpXaxXIB)2?8PyHl?%6H9_j(;)5vP}HYmcXcquSLHCHmO=Zts!_!|=t#Zd(?MI?%pk^hb}*~JQmX6`Bj$WC(K;QgM5i9`O}qaq=y33bLJL-!t`CMQi~ev_G-0L*k3r{8#a0u!~$%incI(E!|fNps}HWIiS<{4OcC(}D$;gl|Ed(H(qBi~cMz=Vzp*xIsFzdpQEf4F4HKiF)S5f~HfpcgJSOa7>iMr|L`#I?qF=AyTP*0FI$pnFzNOAf2mqBXhW0uwP(zePmm*rWt^=#OWFdw-%GY-6am1qb8_ork(U%g_W3m(e<u2c8-iluX^RVFhXZEX%~(jXj2Dp+UDtDQ+X67AN^7+9GSIcLF1Qa?Lq}Tc-Qp{rBzRPsGg;T&yW9TL8#}j=uLq*OdmkH^}CyQubs!l$BV)wDZF{z_T#c{f;VAI#S?B=@E=SluGXACJK;=llt=H%CLNT`s<5?$XF|x<%Y0*BB1M(+>$tJIc%2aYX0HO1dephQRtUa%9d?w>NN{AqQ@i<JdKL`h&fu&z4%e3yIOBq!PjUZm@;(*h|AZs$Wcgw)e)BtZDuZ(gRqS<~_Ydtq5gce#F`rw|j_P83P+2crb_J6UJ<dR_4e2$PR5aT?z`^AG_dL<-(#-&--VSYg^dbk7I-4oaQ8{wpt0;bOPR|)ktW}1z!*?12csjexVaNH4m|Tr+V6XN+DbdAEO4Rshj@~()7Bv8E!vn}UzXstL5v}9ysxq_#2TQyN%D`jxNi*h8kj6=d&6WMzu*NXXw2xG6hB|85yvbw!a5`bi4fn(s9zs2^c=mG>JF{?1sE>UnlWMl0TGsHV-m9F$q&&YxE36L9ja!tAq6^xDxltu!`QG_{jtRdR)ejew{)S_WSHj|4i*~S}($gj8Gs}B8rp-5RpdbS6O}GBHUBUx|Za-K~narP10x)^(X`1#OHYRkJg!b3mSthKak0|#*${GoRajCZSfR2s$+1cFsrSQBU0Ok6zZw+s-uxG}~dv7cAkY}Wuq77)@5oV?X_kp8;t_`3t@N!z;)?`dPU!_u+TF4okip<&z`@Ap-TlDXuE9!E{D8393>oU$wjc<3}2%wGYK3|7~V>rfQ{LR2Y+IpmZIk{~?BN&sI{T5|B#nieVCsj=(PA#kS^x)MlZ~WI6{UO9I|Em5{`j-NfZM_vTv`z@l23484zP-y#xDsn;*Q@1*N$B{>*rGS87+*Y2KiX_g=z)xZ%5A!#0RGY#9b#X+AM3W~@uydLdyr>xfBYc1Qb+g-S?7Nu$x(c@f6~m?{14%)J?)~v^W+JQ<qhUIQ_r53E2&W^Q<l!cxP<}1eY20o_O;7Q0o-ZVU_R7XgGqCu|G$~@sGH!RdH<z|5=<uaoVY$0Q9ZAl40flB^Dv3-qfpfu1^}kr%WjdRT)^a5tC%TlMbkl*+x7Er48lB5y3TelT}19{057cVl?jzra^xp+^&D96?2)JjZLKG`0yVXp2Q5obrALg8Q;KgKC(IiCy4fkS4@?**Ki@HT-<9A2mAz9Tt(s^yOHU>=y*z@6N(eRDV;<coWHkX3ue?N<+!|4njCO8A_okbE@xCf`gl~=3BK7k?BLD|87dGzqD8(edW1Q^Ph3-H)|B&~7d*(1Ern<B2)q8-BVCF?O@g7iK9O9R4iFRQ9v8$l^UM7x_cr*?%tB}@SBK@spUlX)8BH4G%O`r~me!$A&r+8yBxM^qKf;XCJ&R2J2#Wx3HGF`NsvPeVkIl&Rqm(vLEDVNhUyndH6;nmK53xBCSCV66yb<0lZJSqPEM#g-?oo@YS6Ta6Rw*$B|mBfk|!FN-*jcV_!zt;#%xt#Nf9WX%Z{14$ouJ`')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_volume_sphere(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0.0001 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
