
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import surfacearea_cube as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${rkdpwls9v=y5-4)6~tdd&e*iey~*IgfN2oZHC?5{a2mTYB^E}V3;ICVC+PNI^NYZnRc`ym^XDP)&U9XoOvLoxMn8^n3X+IimC`Qw@Q^L*d$_x=5T&+qcQj-%0N#?r5)$UlLMc)3C@PJir3ix*4k&PsA&`7WdEe43k^i;|_h1GM?ya^m*~!VZ%l>{Z3i-LdKz{J_grEoeH3E#kB=7als9i;zit;bF6c!=iCAt;1yIcT0Uc))}moK{mLQRA+wdh-JV%-emrfp1;~iknm(}p-5kz08T~(za#4#iJm|#6s7(ro?uHoncqlUzu;q05<>P=>Lv|2r(&Q@_#c}d-fO!^jrWI-lZ$=i;Y*RstK#1yCRCBC9+kyQ5PT`}yNK?B)mkx&qpV9TL0H-3DY60w7x^B-<=O&GgRQ96+HNmFF8{h=;0wAc15SrLuDVd<ze9qgaS#8ft17^uIo&6~<cK2ra?`s9FUsjdOfY>K82XKeDnb~ZTAf8V>zPn^{w6lLrVja0QD|O&;J63}#oijr4WV?zdBqdv+;TmG!BxYKjQ-vBk{Gjc#eQgYQ~c1b7wI3+XtRZDw#zLGi@J~>(S(y~Qp`#M+-Ht<#UFM@`iFGtR$-(4IAoWF7L=B+K!}@m!VGOw2@{?j=xqGD{tB{IW!d{-d3qfau%6XBHqO){MD5ylkxw`kOki&bF}lA$4<Vb~ocOlm&zNxfj^d+jo^1$`<8d$AJCc#Kcx+<1b%YX0J?Z*ma@S}CNU@a;?(5%<&X6nieS8PS_kRq~TFy6iF`?#&yiJA0IMSD$+UlpaN09)2y=5zXgBMbHCRX{?mZGAu$>dGj^k#w#*mdJ1zjRbFv*f!1ElS0(IAXT11BE@aea&uRp9%p@4d)6>8vKwaS1b#%Lrjeb`1bolko|QELh?Oq)1B4NVeqtbh^PFU8>*r5YUQvn?idc{ZF$K?E*lW%@#vQZR;)fIWI3*mGmDp@ARL*wvgQvs=y`S|zNpYa_6Lbge$Yp;mVaF;xL22tgK=NVmL?^6q|$pMBy1>I4uhnDLjvsMP6^^A_^kV#-H}tQ^x6}HS5~JJr(@qDg>*r5KzR8Y4DgI+>T;vu2>D;?{R+9BaU3E_(>|75+=!4<ETuzP26_Z!Yx=wisr&(*Q<FH-{Z7==jx4%iep!<MtCmL!T-CoLmBW2bcRTILO#g0TYD{}G%5=e;xO>}EPcTQU`&mqWq6hp~vws?g5SNoDj4zlW-S)2dLGQ1Y5%4l-h~YQRkRVQ<_tAGBM6wmLWH$5NcE_~;M;R%&$Fi?p)OdiyS}o_^tgf4q3}rQn?MU27QRyw)tEj!z7X!8Rc^2p6hL8$YeQ?geTpok`qe0)7{fv4#RIY3ou)Z?JgoyZ%_xz6a2>Et>F+U-GEdh)zp-n+ikq9YNooS~}4&k5_Nbj%pRzpZ>b5KFevQZqQWijEG4F(9=HfC*{G%|$)H>bRBlN2RJf5|EB@iu*jgPnIR!#kIvcJEe}-3x=&1l0QHcM!s0gp38-#M<9I$$;Po+HsDqHfVa8<;6Ith{%(S&h>h@UC{$^j^Bu@F9{+iQfKGOSL#uei6mNH|2*pU01iHeuY$}I6%b<LtQ5XW%LjuAYv0&JngAh=S?>EP8B!S7IhY;Z-))WZZmwxz>dLM#v1|Tp>av>WrwEgBW=00NtPz#xOz4~O3h6NY1$7`%OM*e;$xk?h*5YmBV2-~1W@O#$$4?D7v|48Wt)b{=#POHaYpm)cC#c5pRjOy6Od%xOEl`PfPL_a;EosK%t<Fd-FnV}c%CQOu=Y;5ql&?w==by=Wzr>hW6EIU}k^ac7jFOeS(>1o+$a)Mv%N1rB8c`;L>61$(ms*(+HJIVx(EkRhHMe*7(~|~qm@%8}5wcY%og*zefT2~%geMzYdu~}4A<mdaV9t1(A_iJkIzIpHL|qu7ipII?%E_9W7-G}+O;PemI=|{>;2v`JiBi2iD*VyxgTdQ#`B7HV1Vk2<`c!+_B2LQ}-O8WL9^x>nd90bStq@r-`ZSF08cfDb;e2*lc_Jllxs8U!|E?!%){o|X>XZ(pX0i0tT&er-akzcPMN_F{6+&)zU!Q$0BCEjSq9bpU62<E26T+-=jJ$cY-jjDa5KXz0D6lPF>Umc);qp=K%%GNXWLqi0;n;9=FbHtfxqhel2;%JOmHkPir%%9?$T-|JfsL}WYkvM~Q!`M_%dCb&c7N#!>0>T;Dcygqn9!+AdDn#_^tq)#-Z-{ToOoEmGC^OQdFaebxg(9ig<S`ETKecFDA1XoA?g&B%#pXFaY=JH{1&m>GHd5nq(T@^^(xJp5a5}7ZH43N%LsA0r1zn2FoFSmKm8dxPZL#q^bK9b@OE;pDRbN>*n4FWCz6wDq2NePcSB*@z}e$tlsY*vl&SWwS)Bj2EkiwJ*aCC<KL(XFWB')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_surfacearea_cube(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
