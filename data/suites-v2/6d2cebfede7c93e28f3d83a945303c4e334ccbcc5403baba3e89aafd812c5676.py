
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_lower as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}43-EY%K5N}BAe6@{8;6#BdMna(DE$IudCAhlNMHlLXE3YQE^r~}{)^^*-e=7VZJl*WhdUn=!ONvCC%<g>u=EMDdxwW<RTm5?t9$E8`<=<g+_D|M4TVBgANBK!(9$)!cBaN>F(ONUHoQvhy&svFCree9Evu|6m0}qQ`6xf}k!^zCgoUdV&7;1euI#3@(ac608_Sb3VCTV=OJSBQ(GClDFZ+r+sI??Jz#NHxglDf-J=kG<3cv50_d3F9p#Oep#c;vx9u}<UAOD@8NNaXKoD)F=z;kk&$ph$nUbhbZz{OAYDr1sUtg@|p7$l|G=b;;xv3n|_J_7)y9?!MMc27n2DZ30=s?l*?garH^G9>|xeAS-&HMrNgCi8EB}_%OM^h~&=-&&J#{1BmPmYL<o~ukDGk=nY!LE?VxDEqwsddcgd4RPOYH09pH-)z)<9WwkZRS#8J5YCG_XZGkJ+N~L}h{n;H_vS)Y5H@?hcSvXD_^UB!<xd8=i8wACrsK`713Ec4|808&t19t?+<2Ge2&~i{r%;fCM3DVM%os?kBEpow5dF-aKWhvnz;E3n)9d#pf)EQ9+WSJLC(OW+okbz#jLZ^+K=g2{~ZPw?=N^I3KbUY>qV;zsk#<7Ekj!o@oD9f7cXteTLbkUH^MU`BdjErN)q`x+e0wLuCjr9vfD{D{Ajdu7>=MM#>hY5p3Jrs~BCX441wZqfS$uGlUNsa`vq!)#84EJp=rM_=-aQ)wE<E*wQ_FL(i?zh~to#aAydDWKWPwewncXF{7RP><=3^#`PP$zr`BOFGRxlJMyUHP3!M|QWs*P7%N+KNg&YZc1>#!KqUS(`etIi1m1XeXt)@M|f)EJXs2i=k$jGEznpG9kwv?;uc1R83S>qlj$HvB~=kR2bD*sn)tum(E?*l|ppp3=U4Snwj<uHB=kcJgu+7P<;^PRdpB0!>8?jRoxBp$QCT^+qhSl@7tKS@Lr#Rq4k7s1xMGHpRa%aGd<4QU#~CM*Z=;PUKXo;%E~>j_7y94(;KT&F}N$%&EOFGOfwGcPSce95?4*h!%_8NaeqLR_mdBc`$OdRjixKG)KrMN0_)9+&2C~h1ogY3BfQ=OCs3oWH$e)kV@C$;RL*O75cQp{t(@;$^}n<Amr?Oki+Y7T0>Ms+wR_5Yf!aOg1#`Av>ix=zFqq;D*e}fhWh!9Jo(1k0f#@!59CjDNj4=Jfo?)HY#LJstCyBgb7u;pokOjEQ;K6ILXYDg^v1e^G?B*VfaP*nRUB3CtBXpN0Uhz#pzMV{UOP6mat3pqAVbME)$myr?<3v^2G~e8IZ&bakio08vF9+SKt)NByu2s>~MhC@L0ZF^<ZQ%G`-N3JC2Yh8!t>O4ytwB`u2EO-NeWC{!R3YXonIxo0u=lb@tI|pXBL%3%g@(<T{Tzu^ypXZ|9Gz8C`1G2`BCDq?E3Lc*WUaiU>Fh}%17;<7QV3*uL+BeL)p8raw$e9-sTDV7o68H7U8zy6IxqAtTBX?9f!cbJ1)jF%VW&?gcDv@=_tVI3-Br8z-t89d{oJ;J6%`M|GO)tp*>QP0*%0QC!MD+d_+>e6=E-RmGtyJ9h@?Bw1X5ro+hf=|bx3i}U~xZ&6;wwPhlpL@<KYO0(njv#A6<$K<Oc}B`LvPW_}7|J$N3*2LFLl')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_lower(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
