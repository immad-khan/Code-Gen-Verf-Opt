
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import check_none as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~diPm3ir5P#jB?)RQD>vs@AM9{;6M_t(6x5F}K$Jxf!>5GCxvxixCo~uG%#jmg)1Yr>b5j+Z>d{;q4_NIOC&qd|~h_aV)lJrX|)s^n_zqzE-ourbg`lafZbot3_HhUo|1M!GYpE`e>GEu~$NX`qMu1xz}d|ilQDT=2>ap}BRfj;7K8j2!1FV>MQBUs!0qf&HT?}$RQsMlw<Bh{-|5r<=>P|ooacQIn6#8NLvN?Z#aOIZ_ot%Y9er9D+B7m$fMS7q%3>^u_^XO@DYQ7{Yb<%HYi$ObMKWd;WFkrAUaZKKQ<Atk6<tZQ>!Tj(0nGLTE*S;rEp&YdCx8vx2Pl>u$v8@-@3<1l4<tzI>ORIuhT2^r*n`B4E9004B?FyPe(X{U9FCXfnLkjn_1We}EGWKU`h<Vq2YTQBP%<5Vv3vQe_O$EvOpxGCslYo&B3kvp09{zdzOO{giF3d9(nEeMe;MQcf4!$9X$oR`SuWwl^!YPm?beOML2q&PMFk{Y9=D6tfLp$w*w#htNFx7nVr!Ea1#gN{mTyA!lR(qK{|5^%GB&CV@xWa@yk4)LZYR40#mXf$HD>I~};$7FL&Py|}5KD^!n2hPW^YXwl<L}Xi!%-WJ}nTZ!lhHn;+39+&|EDBJ)aVF?SD4?mLA*PBH+0f}c6M~Ax_2a|W57Pa&isasd+xOnxE#}7$?jGE|wO6o{4+~x_-#)rp92Hl0->U^lWNTkG7M6PJw}b-Rr$>HdZYP@MkLu!P&@>Kq=SFU&g!#7Mw5Dx|)o#I|&)cP>cbR)@jfLa}pLX&Z*&DiYVm^IweBI4GfKOur8))2^ywmJu!*JSoXiNf>)xY&YZtTUWU_I6oJ4qIxC@t|I)(s;Dre;~acpMqLf!~HvIxnO$EmWCY8ln`UizxqS4<xnt+WoydM^!3Y9KOGQcw_han;@y_bO)BOwmAhp=R}ioKPpDX+y1RIq4OaiR=9I2+m=<d{v4mz;?-)EreK9FCw}XU=-P?ofxKD6Ic(q2gKFj)GF$6O3(mmI480V>jBtch7mty&O&Ir2<;iptlY*BnA>&`ys7-<SXhH@T`7y<54xrPOiBz?1lZPe^AY3R!HiLu7hr8!6#v3bh4Y`D1r3oWMT<I8gMo9Y1tQXh`5vq|695kRf2GfN1W+?6_<8w6UXc)n2XF<oV9sfdV$kc6oh_%7Dxfy`lo#VT5t{tK`aYSf~I%bc6jbw0FOHpW%I{YaHGi0UxZ+e2dFtGWDrDw13iFPpJqm9>`{dT<QrdYNt0F!p!6wT=nRg1h7O33rfnAE4u_kAQ9Xh!xJ_kRtH<Usqe3y|FzjG4Mxk4GBokU6@XhRFUtGm#fn?$9DfyF*Ju{6WU=5To2|mSnEp6t|5<4^8nxYX0-bKkn~*fBQ<lc=XFxH(t59$)ErHT6y`ogH1kr_RH}1`Qsn*U;ldX;N<wuCV%ITH-7r;@=Kfi)ejyA|Gu1F$^U%qpNGqDZ*4mAg$p^K#l%N^Q$wDFWi>@Pt%IfAcUhzSWC8J-lO)t{sfJm1C4c_6vSV`Izqja<-cDDm^ta&t6M4&X`pwzd*%N)$b3y-)yM`}A(I`q6flu{juZt2A@G`Ts9Tfwuic&Z*Q<KEQ<SUD^n`+GkgVMY!@b}5lL%=X2<dJ_)+~#Py{GeLsG%!{YiAWxz^{(IVO-&%(CZ06skC|45iM`V5f1f@&`R<E!GeLe$4EDPHA~$eB4T%f23cAhBFdE3!hTBg4en<}(53y`tajga=Dvu22bv9<ir0`Tl@)aEeYIpePXlQ~(tbNrjV#JeQb9q?OedGaK)a$TgLN2p$J89V6asmJI6AnuFZ<5FFrvCw5t`uG')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_check_none(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
