
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import count_binary_seq as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${t4e@xV690%|dNa+MU1NrTb<e+^A)*&2;{63BY4xAux5h%xxEBICrhrwoo+>FU=;<yk+I!FR);pG4|#}Yx1P{O1m#mibq<avk;N?4<8`MKkskDCvF!1mf_pXYhrpXa-WyB}~k9LD<Yil={!@GFmF{)v!S)C$!F)fzPb)rP1l3H1fk_fc08oj8ihwdm>Um61f(F6-%=<)5QEnzf<Y%PvAhbQ`GEs?M<m`QvD!3ea|$o$!L*H-Tt8s4%uGVDA^aIHK1;OIEmE>t$Qhh@Joyd?R&xSd+KgqU-}}lEYjD(FoDn=hb);I^-7GyU&+ZVTVX+?ORYgyWr#Ibs+)w`!=YOm9=eDzehCX`I-4coyN~;Sm)~~A-ZNc#lF=qe}pN%Xh~evV;~(^Bkf#9KdALyvZ`r2{u5?vZ|U&v?Of8AHBdXOH`g8-Z%>iq%!WW)($BQsDXqlBolLbV9zVP3Al6<7E#LOvT<@N%q?Qe*rs!ho;2~e!k<x=5grM__okND<WRea$O`T*IwQm4)=!@&mV*c^Re5Ig4=VYaS_s_)=<t?Y<dCzzSQy&Hm%XS>Svug@Zyv|&!VmP_?Fi8=04=<T(H#h7taLC!%C~EEZP`lk&?97d_d6OvA<z4(WqN1tbD7j7Sed^p?O{-;g>v)%c!6cnc+Bf_2(qE0ZhZ$;;q12t(TJ8?V^E%#N2eTIG50q@i)x@B6wg;Ux2mCPK??8Q<v&XrW3QRHzR8f7{cR;faYX?D>gt9J~T8y;<&@R=Oa&h=P-s%z1!PKe`lLPsfSv_cdQBEzxeu>}kLuzKLEoT!{dEqqwpw`-1YL7LG@s|7mTIIpb-?~A8dx!%~RET_;iBUXTtm(Um8Y+MMqyzOT=x2J@BbS=^__c&kXE6Y^TcnpdLbNuR&JEC$zuBKX&xpw$*hkb;^h52jO}8q>yQkhD8VKr|R3v-y=|22gj)O*f4@~Xveg%`9qV|0qYSR-R>`O1K#V=M&J;ipY-5YvBH5YjfR}+D1w`e=Rx;!64)D2W+YpAFZ{EPQ20rXbVVA<}E1>{v=gK4X=(KIc_x9!>2u?{rc%bRs+iy<dAW|{6}eK6Cg{5qa!4CqM6h)(XI#%Zo1eMj4|?@iF0$zFL6uaZot7~kS&-)%W)LCyYIhf~$KS_G&^+u|9WO&6vUWSZv4SbwL}7$&&`G~=*Us(R*6oW<|dxrIaRG&{M#XFkEcqoA5J?M{VFE8gmCP-|^zQ@`{E?kpPgNA>iftr<y}!zs{-^{;i*rVe3}`JnIkum#OhExwtVrW`b3JfABC*tY>xw!m+BRb;>p>7W}0{z}jMSt-$-pgIR(<5*!L-iJx*i8G+KZUZ+tGjt8EwhJ`AK2Vz%RD=I#xP$gxENPi(caI`{CDdCjf!a;gGvh_UO3Wb#v{7+CNyUGJt1+N@|8LcXvfE;!X-|I{7*0@@zW1zD@;{y0mZ<')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_count_binary_seq(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0.0001 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
