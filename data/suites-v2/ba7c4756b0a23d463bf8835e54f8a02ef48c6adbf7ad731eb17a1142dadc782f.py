
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import angle_complex as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~#oX;4#V6n(O2qQpqW0R@C;MS+S|g=j@zv=EIFb(B_6rz|agu`bo2b*JJ&RRlMT*s7EkTu>W9)M*uY&x~3u5(z~F9S4J0su3X&mY|(9j>(tpU1<BK?-%npbML$7o^$Wb!*v8f_&eq~Aj0@;AgrEd5_yaci+sh?kwQzHz#cdEYMe7V_sAM&8;=k$$Fsu`_&?p^?7nZT^WOR(ePAHQnO+!i&#dw`lO|lU@dahVQI<FsZIgF^0EHE+52`Nr5?IBfY;ccBBx}n|T(!a(z!~!rG-?+sQd5NlZHaRe*x*<+Qn~2vdCyi+KpjQ9t1~ZD94kVmKg_t~9YNRa`5U;}MbX7$8^7;$o~A+^KM%(vOfPKsd;2=pTyNLcpBH_ZAtBM4^EojS!>xGPRcKSku0ooT=l@NAw(&5|S}zv;z&szW6bjq=uY-8D(H|SqOY@#eT3G%Yg~}s8TI#l`4-NE#C0w(wJ-|@!B~qNz=neV^_oI8ind>m(C?GGc!?j>s>G*}Efy}&^`J<E2a{i)fz;8tV(AfNMcm`bjykhZ$8ybLTa~*pJ)2x8J4@rP$j8l3%TF?#8sk0KFi&wT#=tZ0?G+N{U@qD=K%*nWvrzFyh(FN6ef;<a;YP>l-IEAv|&-7pW`C`;*_w&Wj-_YpV81}y2fRFIg)0`}E?bH$cCT1O2^aJN*(!E8zCUt2>#tyx0JUjlJm51+CMjPU#jk!8aXRTAqI&j|<$sBDPFL&yH_&&>c+V_XwV2`UIQTCu5c5RLu3FrXxXYEV7{ekP~VQ*o*^uSA8-K)d}s^=6^%673ly>-z18&o$pJ6R9qrEPR&*dG<V@mn_6IMB@X+WMSLGsh$H1WnSTBRVK_FR8tJlaG@TH!SG8h`aR<D2D!ee{xnGqlb9G^)mURnPGpZ=FD1O<!S9-J0BVL;L-N275x&MApW*qh+lZ2u7NqP-Ci~LvY%f^=d`ff(DyBzk;R_B<WCZ5OGDz9HaY^|M`Vj?c4|7DXq2>lTjX*{Be189kKvB^>)23fT1Xq@OQ!(oVr8|0LW!KtcevpSC?3`e@AQcovcb<S<LzehTS>12J}-T({bn(TaJ^@OBU}57=pz8~;(a8pDv<mf@eI(txo;bPEh#(htApymK9Z+zNA4|kkdL<X7J03IqNb4NGEU%3Z!lha``IBOa<%|*XFqmHpQkm(YvD}FB>8t4^n5#irvFyeYbY<?AM*Q^4_6E|<+Ym|vE=65>r1Zmq(AfC*UdaWEM)ZwBaYHnjr5;AlHp!+-LoRMiwF6Gi0U^f!K++NBF7)X3JXFXK)(FrNZ+g%JMkR`?k$^pGR@-7vA^ry_{eDh`Lr%1fMUj(>s?%S*PY+t4D}83C-I#=niGBniih_v@5cz=^qA|#Z*dd8mrRjMMGU&SIHkO8lJ!2a^atLT+~q0v)%*RSI}zh_LTR+Juj%ewG;Wdh-p3+_`#Dwb=yP&>Beb{VV-@GVom@wv;iFs=6KcJ!^0FB2T~(G}&c4h_D6eMa?=R*2ClpG#b8^%ruO8-~VSgC!H45;@KfPn|UDx20Fj_?t0zmh;4&&S<fjNZdALl?zuri571AW7~67A4Tac>88Rq7hG;nb4`68(~<z4mEJJv4V)Wzw&v9;zqNXRE6xmWb-eZux`uhdG{y-v|fZe3k%liVrQD@1lkBVjW~ZEYxHleB8YbfcwvlNzam7?#X#2P+sh#EQeN)mI*0P9huvb`_kH067ka-(hG84Ky&i6XnpRfP9=%rH%9s-4Aen$7wfblsN|+rtcUiw&m38-&*U!Vd&rBSACD%ky&?0LLwY_^ecu0ro7YI>%jHWiA9RN9Z0&TxiQ8}H<iH2qGKKB$)qnpx6xZ9sJ%r;K?>fjwm;I&=jtV#2IcL&qF6M8RQ-D9B@-ro?xCZ`;=(ShhjS7bP_Fno>8Fkz+C%5lOb5VOjJeze8F{Jj3rUSPiT~+Pp=F`Q`NaWs`p>dNvg?@*c2x!2({0-&Z5Qh')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_angle_complex(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0.0001 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
