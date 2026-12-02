
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import get_Char as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02wTTc@~6z+6OxfEIof)F*?n5a<$sEHUABWm=4CxaUw^l8CfHWq4TrwI~YeDc@m4;ucAXQ%D#IlHsVEJ!e+A-g;0JNNUQISERo(p~3-!M|h2-`kgL>YaY>v^$b5>*un+C)u2ST=Tj?=)#}x?)MMA^;$=6D0pz#aYf%1tx&k4+j853!+jC-4<)OPC1pvnl7?9y!C2!oQ=%qG&m=k<`vxZ@Th-5xlTahT(-0S8L~uc}tNOVPi0CM<z)St{c|x5!Yu1@k%F7sO(I79`y#9XAP7^2sZ?0&uO*m&Si2|~yAsQ&L%I+GryUHVg4xhs>H<d`gXc~AEgE%11Z{RnmPJD|Jqi`>Z)o0Ra;@`{Y_&HK9SzTitp9ANdX3$!$(@gOO{`kXA&ENve1Upx;Dbw+LQXTV2b&}2KkGC^QCmE3`j5s-J9$H9Eq$e0Ds>S^<M3rnJp0~o|ix{DyaN};{8_Ahcuw~VEg|vi`);v3}M_xX}vSrby;r$7xFRxTpy2-$tP~wtRvS{Sg>aSwBU(~&!<Rv&M*%Bf*sGO(R%A09=%cqqI0T>=_^h$b)|FN!=ORoY|sw8#2F=C)0`4IDL>SBF{extJ}Z*z$`WuS9II_h%~Mk=NV%E&Pr8Ka?KP!9>!y+%~7(-7q$kJs~PrlJx^=3#Z%u6zr>{2iV9Pny!A>xk_O@LIIS$_*T{?xC8s7|n#1W_FHuk9xb}`_2b`&5Rmap^{QwD<TY(*U*yNSrO*e>(ENPg$RKX?@?0vV(x;o?YNm+C{a1v9)LyTg@e%Rmi@JbHjC1-i=m#3UFa6`fesYl3&HOb77u+&AWoEbve`A-Ju>Ymz#}>e&3k<!enepnB}lT#*s`P@AL0-s=S&O5u2^`8FVFIW3=NwNbPEG*^RpujZ%d@amd&I^<2XIs@!$k?suB@A?c@zpU5061IWW%W8X9plLz%Z8-RJbGoNn{7#(F?;EQ}=4nDIZo`55dReLd*Xo_v)v2-JW}&muqP)+kvb1{oc2+RgSKkSHOTdfw{3nn{%WEk1W$Rk68vp;xEl+S7!?-_r%gKpBPZ9697f{B_^}4@uqoq3_eWcf90cVeACs*3>nO(>qq4z`{gyc9Io%QI}$}z&8cuO&|i2s)h6%rwmjZ8S8<ybOT(;Y9u-op(F#8z(oE+AR=N=U4=9p7Yx0%%qcz5PgN~3blF_6!#ng}bOPEL')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_get_Char(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
