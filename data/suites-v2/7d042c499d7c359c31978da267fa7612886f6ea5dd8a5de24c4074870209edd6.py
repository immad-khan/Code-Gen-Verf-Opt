
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import index_multiplication as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Q6U1%Of@V@(g^4pL!NolI4Re~6aQHu{+q~C$?^`-hy0wO4gSfcm?em;m;B@`coBKn|DS}DHNh%f4!Q1V$peXN4|P%E(t?I{K<f{I1F*}c7+y_?(Hz1=T~dAQ8Y&Cbou&dkov?05cY&-3Q%=Y9CsnD@h41cY_C^TP(fO%4M=IK<#CgNMb47TgW+Cor%(kW#Tr1OqX92qU_{CY<JcM*+TtQ?<}&7!l4!mkyGSQ#3dQ2-Y1!?;T9Jgd<`E;}bt=WT@CBf+rHL@I7NNVjq`o3gEjr6}+lD#qr~SU&u<wq-Y}QVf5Z{B<ZLaF@e6gnWf^hz#en1Al+`b+rghON$=$_)8qAAx@&-DIx8KX5B&A`T@9=WE)o8oAvBxANOu#|h|%Or{Vq%gyF~CLz>`S2Rj<1jaC@=D^?Co2$Nv6m$ABLsxUnDxcBZ%)ftwA`=yfsray!rQj}+Gsqg!nBvKSNt|Fi{eWmk{@0vFsG<4)ZX;4fI}%=?|C=>HPjbvg_JOmr6leRq-TWD(6x0%J~m_VA45y+F*&1hSh!>B%ns<XW(moA4WaLfgGm+dZW1RI_U;&8`8Z(BhiV;##W3UIJh#gvMgMb(rjnSxqfglf6dDSxe;f#mu$>f_p2l;=VGj<SuEB=A$LM_jg-xXAXr1B4K4;BT0&}{6+f~;x`7!=4+YRs}<R^m}kSeF8-LJFOqD+#8NVP4W<GWcW&?cmZGqUhQ2Rq($)2SmY}Qa`Y}aE_;x*=Z=E^kR;)dBvK{y;EAtE9C}dqKlhr3jChtojY3<GX1NWNbN>dQCRoAvSb1U?<`PfO3tP-c@VoM6<dde6hM-O?1>P6N>&U4c^E5h`fm?6>L6Wf;g>e!E*$yen}y&HlAD6#1Z>zvSu?CDrLD$gUr3YB|G7Cm_O`)7{4HCf_U9<_E@$6_au{G6Dhi)~7?6dkcXCH}s?rtj|rj^Jn#L1>P#>Sx7QU1?KMMHeT>Y9iy%&*Y3K6?0SI35J@)bX79gvRp_buT^}H8_ST!>T}H5P~^vDD^tSK+&ddqzODB6D;ECVa-NTxXBJzUx2AiU!u+i1JSP6%<D|K)WpsA2t*-0M6kUa^*oe|lx9aFB`HBgpVO+4TvDuBzOQ!sS8KK8n*+!o{aPHHeZv2;sSXHd7>6{~l1Ft>$`RV)iJU*JYWh?up^Wj2lM&Fq{SEFXBq8iFm#ZLyjw3f+g;B#KKUO<X0XKYR5{Tqg@M~5?TcdW*qJQw|Amk575;9ul$0Pstk2L7>&{@(7i_vOTEZ|>>)-tIB)x+k7LxsQteu5uZ3j<Z22N5dF0*2~jr?vTpY>HSCk{N{_7cW-{ys?Xa|rN<<nMje!f)IkB5toCT^^-I?2^)^YFuY7y{=IrZb+|>_0I`huTZ*m<_VaZ8Wy8+oRAAKRk+1AXHT8Mf*FzOrWQ|fsz-pd$AZ5r>E6D$M7TELcpcr8fde-Yks?rmEcP<L=~<&nancwc43BE~Aay0}8A?CMH=go2Jjt}js7!=Q^IxlXv;N0#r>w^33^5m0|OK+K)NT5Z0Us8T)CUJ0>vmi3?erXT&fo_eoUmg%|A{!0BuWPjLio?W@?!LK{}`?=Q|=>J}8W}EKGA{%mF3sOgO*x3q$%G--gjK*|sqJD<sGM9T;_}WH0Z_x-hCcb_opm5sxr1mKQ-1)?@sBAZ^+%qTRdF~PJ1Q@oQj;htxqZ30<qMdP6B&x2q-2tl^HQ(VhN$pszy~<dz{rApB+V0!DxLR*3j?U;2N&Ct@!SacNpS<wdbce)Qo#@k`ES9XKwxH3gva$Mt-7W{!H5ym@i>7mq6rH)}q009*?elHvoAoT(luo;s<F1a7tw@`XMpcOLW_a?8&)_=&{*}S(Uk=tjr)HOzQhPS*nq=SBkfzmF>*CzxKpJo1A6Rxu&xudSXWUeMcQ<_oOt)znnPC(!sq7LbUJFhN7M^;Q>2r5<g{$a%x1mjDcG8!AzW;b|=;97{CkK|Fdi#N^ub-H+*oXJe(`+lPX1`JBJ+$%gtGE50;eNSy=;+yZ2b6W(N;Q>D$<nv*JP8#M%W(PMWyO1W2FJfpqdVpnBhU%v@KG<<Nk1m~4i(N0t8?Ede|_Y`GbazOj?y(6-CB;a4-Hkv!{7e+@%uj<usg*rQ)aqthG%#dj(_*n8}E(u5}c#FrB)O>6!DAtT?yhY_@M5mevhWgZ}bW{E(=D*F@U{=gRuAI4-b>L3YJjicTYa=P3N<f><ViaajK7AwLAazAHizavj')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_index_multiplication(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
