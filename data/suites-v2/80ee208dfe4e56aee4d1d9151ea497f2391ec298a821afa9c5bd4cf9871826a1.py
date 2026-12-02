
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import tuple_size as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1DVO>Y}TbjRy;Qz%dcgg9^rmo`yaVG3#k?ID52El{AXECKZew{;S?CJECPic=6EKor3*;Eu$FD?fmLu@+aP{Q+E>L&<yNov)o)&#re9H_%AqosWI<=6%h3Z)Q8V=Xu_oKOpc^3&~OhPa%0ds^IS%k-zgBeXvtB_%I4>52}~jH}22?9&7J*Z?1KF^Z-;2p6zrt+v~U1?$9auwdw#s;=BFoh3>{Ws{??3(Cn^uC~E*9eZR4B7pqYf$G^YPTZzug;CvYzpdx`A;v>NmNJWblC={Lq5L)F`fIw?dJSV?f!QPg(s+Mt8Ep=(EIxUvAAOZf(i)Ib;`0+eq28P*m+#3aPZv@yz&>Ky~%V0we@*$5w@i-KRc<&Ru_em(8g5ogDF{2W#7SoGSuF4Ur#aQ8xkeo&ALb6Pc;BSK-6`kkkEdHLSbNKrvolg*1k{X<0J0vetCY!I|y!8S00eFOsFtIHp{g8YflDqWjG`3Mu<$T}9g$Sn6lTe)EZLlZ`Jgcje(P3|e<b(tTpO)fD>a6Do8+Ve??j(PIHlDJMKzD{Lu#Wk7a{3w{d<=@y0_bsg<3Z)66Z8yH;w{$vB39l`VC^dcCS;4XO)CUuZHV1mjLtSLZ3~yRB^FYz8)ssqp%+vVTZzM-j>h5@Q{xnCpNl68$*YW95=9mgvYX(3z?a0831^j*j*Ase#@goj9LEiFz)#BqD4wmCNoYGHS3`15Ocs*sA?bu<WmsDc$y!Ldx&orT3C?$Vy^Uzg!aM}pYz(-NGd)cjvZ|m-KWJ}m_B#FA)%N<%A8YfkwQu+R>l>>B+bpiKvrQX(;4&Y5Hh!h9YU)8Y-!&+%L(%bus!dm+Sc9U=+ipN{6N;Y4O~8$i+zd%?So=66>mk_~);2@(Nl56hb}J;eLvm+W`!pn<A+pT=EXR08n@M>dxdlkpe`>kc*<5R{-<ISM_kjcFy0pEr(h+js53Y2s(zece#-=4;6V53yK;09z809LQe9T-z9mu!y@7cwsE(s<M8@MoJ<gu7G(KB9bign$pC`gIrF|{(8W{!hQPA<S=sS0(u(UD-N6ldeWM4(*|@~P1ttSZ`46Xhk_?rgxe=sOCA3Hz>^-%)_6UltzBh`-0XoOc>}5guWyp_lkb*lg%!#8?qBf<`f_dkKryGU#^8pxdT#65B<`84Cd8VB2gu_Ej&Z%A4Bgub!d+V*;1`&f-9+ia^8$maaa^(srA}#L}U1)1NGhQv^1~1@3pNRR&;Fv^P4wO!L(G3dM4HY6aSdAU7x>>W9!>9JZ%Tmfue*(2Qx$#v}=FDci0lisf2@Y9>NHg4DFdOl}L{S&ETnM?{~cK`&SGCuymw&IbcN56dReMZ*-<j1r4fF&1oC-;OSNg@-hPUk(li!m&6QS%V&CB)8~?oW4BYLa%U2OG>riFuV+yD%vuiT|-#<3&*XcN{J+lh7i^ahyLX$*1|Dk%9b_Fxq2jCzsQ?1R?TvLAvMry&ASaT#oQL>Lz4v|t6Hk3%ID)LK`e~<L)&0W5|KIkUjk7>OS_(CtU9q@FiU>6XC(4uR}{1+E!ZHVvC(5+2kFuR+RW(EFT7aCOmR`6Ii0C&8OD1tdMI|R?JFq0hT<FE_AM0OLGe9r`vHpkQ2fZ-euCm>C`_5gH5t>IB+}EKMWpNO&vfp#|06(v8F?i^FU6tMT$A11A{-`49inb<zGHN34w)4rBTKr~M?>z?e>{t~=JpPHbGUggJG`T6m2Y02Z)g-De)_^Q8Y7<8>Q}nm-LOyeFiBYUj9y%xcT|flOUK@LcBUCs*&v$5wd5?+o$`QL>`$kQuu<$sykiu5>pP?RqmR6VTExdwf#(%^JY}I#p{AkietMB8n=_Zn^rKg;y2~fAvKv?Q>B@|kj4?*3j?mlm(-p@Yr{)7oj*7zpj)H$trySKJr3*UhD9isU!$T?!V`DCFV&bx5vB?cXH31~o-mPqLK~{be7vU>62ysF|5c_$uAJ<k&^kax0n$5IilxEGG$s)`GdlEOvh`NFWOWT;4e|I~I{M+y6C=<0x)y7TQM&OX3b4ubVi!4NQa_j{KOk2j?4Hp_0#!-C%&RSq4iJe7d!p`FgSg&<gVu;pz_gb$>X;Zh3VORP+@Ph4l8KyJC?mFWsj+eXciI7>uPJ;18!70~%?8+MS6FyT!?w*`d!(NBvl-8>|>jmDL(XR1vtr>AwTs6*PW+Sw#Snw4~_m77UA0mhbzKHei@6h<?PBnVL8)}5%4!&C!alG7NmW*K$JHe<IbLm|9Xjw0y=XXy0><itCD+@(9M5@-?KEuJxqtb9+YpA2n=6bWP8i=VT{A=v&w#spV`{4$z5Kl5nIb=1!Q!yo3lZMC+d6YxaP$k*6IeV?z8_OWEM@cDeb7FejR+UaQXXEgoa-xo|N^UDb|AxE@f*7!@#R%1MMNI<yKW_RNXRyaUjcIz5*EN2+UF#_1U}J35MuqL%d!d4Cg7b@(Aq5BZV@HBP!uP``;rmU@37LkMDv6el!AU%g)Qww#=__#4CAQMyQ$3bssA2?pNvYQJN3wR9nnPXO+A>g~Eb{7l8*pfT3{4WrLay`}FOrDDX17h_3JiOy$r+_-wGPF%@U<_fMO8B%|Ap^iChjvD?d0ZBJF(x5O9ASQwv?@8+RMMiIe{%{3&aUbSK`Lo0-d%=?M|{-k;?@mQ##9O1IRdXET_od^Q-oH;IG`aFBv=2NiPCuWN-nT_H=ikS-ph}kQux^JuT4EtA5OrT|FSw+}~W^W~JZet?OBG788#)6V<(rdKJ9W_LGSYnR4P~x?S6BsvN2%)Ce&}U)iKa?jzmRsJwu!G{DG^3Au|gv>7GvWs+8D5@xdraxqN7Q0!r3zp}I>4Ya#N+Q0!*Naz1i$n-jR2Oi$oPC!e~lN2q>#2IG6Y@LBs{tJ5f5C;')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_tuple_size(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
