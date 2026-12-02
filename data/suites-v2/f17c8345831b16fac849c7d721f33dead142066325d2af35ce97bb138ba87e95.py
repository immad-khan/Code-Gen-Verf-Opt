
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import odd_values_string as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~#r-E-SS5Rc=;LmKl{mo{xkrZlCc&`C>~4g>U|rlOQ57|O>W+5w&AG?uN{POR9z7nt%N@y<Wu{wF-4JDpB@pO#d+_#w6x-QM2rZ+CyY@{8`u%F2!Ei%R^4YaVL(?E_r(TJ4AY;$S*D>>uIkVASUq*L-i};Z=XcudMgH5S`#^FFZ-F%~p<U@f*M8QX>A@VJGPJ!lV9RcziO7PREle#;?a)KI?SD{_rFkPx+G95PRV@@|RyfPef_NY<ewK$g1niDlY$8bzO&C;}_oLdby4&@(rq)qe#7i%*RQUej6eG;4tVN4UR{r6AVwVf%wtZk#M%pQn~yNvVs1<lCC>MSGpwVA)oKd-uMomYjzkE-=YhQEnDY8DlCxJ*U6$l)~L=kA<n5KpZI^biLjmlIkA6wz{Y%0gD#S8J`>+8-?%s5kqDnvJefIc6J;-^JF?n3F?Cqbokm-~1N0YTfrONJ*e7{hKi?n*h4)o(D0b7GV9j-COlB^xIn7D*z{gc*@&JOWqYeAI*YQ;Z{OBQDWS0%Hk32CW<O;bRL6f$8fH#>)<qS_v{#uN~Zb64J^@U7K{-rz5mgI`D>I=ccw{$An!g?zMjv>HlMZl{d)*iCMmJhik|LoC4@%D6WjO0-ED@abO7|$wLtV~icj>Txqtg`Mp1o+kXEt5By&MFiB)zJobQEOfSxghf|@^v+L7ecjf#A?4SFZ`+;R%IXTSum+&j!l;3sb)2j-2p;AmQ12|jc~Y&DcC6b$X;VC;qI>Cm~%pHTR4^}tR}h?6q2x-WZ5M<{<o<vdX!jlyg|zkh?W2>boIcN+3po26RrdI+cnV%NA&X_o-V43qpNf+zVGFLr7dOfqx`y*l&-75a}qjK>Kfe-NgHA;^PmRGk_KktxR5W@ll5~WFGE7#inqVC=F7q1L^blA*QD&10&FGoGVL{%(jI6F8)*$jns(+U(=DIF&eJ!u&+h6iXHqE@yA609BwvE;JF2UO$7V;R37A=SC>RzP;7^bXqW?P?kmM*aUFP9j-2E}rv0y=0u0_!29}-mzWuAYMeD#z7Y6*0isTA|S{Hz)3^*q(e;O+4%aCejFesCDEcxUb`<?pc}Q7zT_!~yqUBZlY~m)jlGEm?CUpv2fdigCBV;$`X|p;3P_S+0B|z&bquS!*v2l+hHy{Cp@c9op7z0w-2X2rM)|%Vs)VkezO(b~>ftvaul8zqzi|^gmf<6yW`0DTr%zQLfKHHnmI(bRbmpeJcc15`01Ny5#Qba~c^g>73lY$a6obs^_3hd=`~fd4=ylO+BvzRb2>Ym$Gr()zN~MgO6K!l|iadQHDB5fM=O~K3W)zujYX)-}fv7D%5#{AXHTEYqqT^=uzG=$yK@vM7xp}5ty=HGf^DL$_+U9kxlzu$$ocSuHn_X_dbXsQ(Ph`FvSts<s_CEFQc2Mu_}$t8r-97wMU289iQIkWyt<yKGjA_-oB)8ZKP!BP)24UXe-#BnjFDQ^JyAa2H>X@WeSru4DsLHWlp%swC=XcG0z)S+srhpZw;ir@R{thcA~G&5b01Vi~4wBGAvJokjUIXs2P#(E~F)$Rsr%UAZ|C#>RS3Jp)fA#j`(b?X$+PiZ?wE8L<_BKD2`QP>Hcsm<oDb2+Nf~um^oCQ9!B5HDiQzsK2Nf+m@;u7i_yHBu!C5dScWbK7Wzh6(OW@=v3NP)NIQn;8;TDS=qXIK-<q{F9@x?4D>YeNw~r*c9P;O+fkamTzd}=Anx%FmnmU)x!vy#|-w<Qbg-J-%P0dgwZ{3pGlYguPZJF)eLdf55GWi3kn2lj9<IVz9QS(&TSDx=@Plf$-GcKS73ejW=%{f|JExMD`qG@7*9FJVVgQg$Kjh=etXHUIUt4K7}-?oTf;<Wr_lF2V(GATB8H#f)~;Wrenqsu0^?m3!A``?R}Y9n)JVVXEA?Dz&dS6i43!LhXVmmi)+_P_PGLCBus{s;bTKzI')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_odd_values_string(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
