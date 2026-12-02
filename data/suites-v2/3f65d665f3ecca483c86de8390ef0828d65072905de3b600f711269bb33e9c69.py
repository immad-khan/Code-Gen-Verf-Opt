
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import int_to_mini_roman as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${rlN0(G(5bf^QGd)R$FbqKyvtl~turO>S2X&#O8Nz#n4_<>dIzC5_5z|6+3Fd?W{}H$_Ywum@##djcd#hpd=FB~n>sHm*7k+9q8f&r(&H7J&N&T76Dp##d$Z0{^dFh-&{{^VV66DU+-}&LZsH!=D|J2{}%|i9$bG`{XZTY|D<`lR^3=dVcF9_}QLRGH7toL5!&~sBQ@m@Qxpy*C!qL_CT_%-t}c8%)aBGpu({&8P`yn>xd)Fz6&&bN~ED7IEe0Kk~f5XHMOBvf%h3ooPjxDTXso!WdImrA)q;&mi?g@a6#Gmc@%n?nt+7nj2!(ggO#<ug%#)c!%S---5B`36z$45aB^6xp#<0SfZNrZ2H}xVJz)lkDfP=#Hj55cV<g)XL#{*w+&5>5mA|HudiK>?yJSfnWweH}sF{eN!M%slauqDdcQT;5``Kzc$dUmQv_ov<;zaw7-ygCQJt>`>Yoe2v{$PL31?F3H5bcc<#s%Q&m{FIyIk#U(!}rRH#G2KZkU4NSQ~y43Qf;6cm+d&$w>}jm`lgF?A$Q6AWlNR-3Hd?X96By+s#q2ls+_7^mS>^?Q7?C>J;H=Redz#UAlSOVgT(xCDVb?87S=x<7=6+TRx)0$C9409hIk8tB_1@gQ?FG=_7zEL4YMoC>T4S5C<q8THATrW^^RC9dxeB(Y-mh71{67Rk-niMSpSt_u?g;MT+<Ko5k{Pz+b;-~c-u#|wJ<f)v-H*J=!2s0TynB;;OJ;#EAZtJ6$F@_i}WNGhAcb7tkyO*_haStISq-Rw=#;_E+}D1&sa^y{mleY-LSM3uQqgqqk^d*iT>$gWTV8s^($%_-2FRs?7EJg*L9;Pz8u<ZE$gf#J#yPat~>`r8E@89b5hgc(q_G8wi7B6!Z88Px5Hv>d?psdzL?)0~rnj$h(ZyDr=2a(tH_1zd~2@KS)wy}ZmI`?24yVu1bak{8KP!Rys+(#qQ%_Ptu*T)qWL-uBVi26~K(Z1VoW2OVt#ek(1DfrEY);%ud4&Ja2FL?U7irqgOiaNkfOF!^WlWN*tS+77btN3vi>^qdbWr3U;B&W#HCY35H^mmB?hntnSAA0Z0pzbUd~7hf8;Q+nMlXwkTh*gt%M&S(h0mNdODvrgO|Dmdr19w$sUgj*Vu7-06-U^c+7Gy*hzGY5+p7GuN+{am}rzFsqYg7g>4C)1)Wc#+`nxebJZW0%KE!R~(7`K11Sruh;>SA|<=-S18fgYRXOEGn}@1hWE*)=kGm2j^@Ndcg3PAQG%DBwr9+4jw>s1w^Td+goz`3;cwbgf66JV(|92PHz<-shN0SIp*W$ZHWcHJZ)hZ{4KGGoV?0o!ux(jSQf<cby$d|K(81!A+p)nH){IZO&<Y2>D<#{_nPJXRLgT~VB7pis|ktT5jayC(RX5r%^P~FNOlIf@NR6Hd3#*?*XPdwVRc(0JV`mG%?TrJuZu4X>iI0+C`fKe2b+gzhE54YHzlJuzmLm{q-}Wli*97@@LCbf`1j;`O$Aa9c^;5Yw-Up{f=?u63h%KP9+hT8O3vJ0BuAnfH5{~HD{Vg_)_dtP*x}f%3%EozP7Bx;8Y#4mZoRn`7%uaqy0Z}<%?S3%`t$E_tjYi0;c>h')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_int_to_mini_roman(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
