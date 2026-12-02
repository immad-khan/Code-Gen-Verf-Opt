
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import maximum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|e-Ye*DP6dql+U8^-MdugvFGz^QLidyXyAtoi-%QVu8a4M|yTGVDCiIosV6uq#plrWPXQifTks3Da>?}#EIieXj4o@T9XGqc@0XYRe({J1;ZGv}P|ob#P?@4n6!1R>n?+E@8;nboDgvLKVP#Nlm^^0<1H1)1TtpSoDoudQHP8oReWxn_)?C_ijfo`s<z8UV%GZmZDX6}NUckPV3c?hY2EOzrV+K!c!90fRFj-0(vM7pQIrf^B`ru$}cw`C9o6vYXFNNlvx;$UzS-H;au$F=#0LnJwu_Ov$|R6ibxZr$gOvX57sS7+LLnw|ty{hC}2dCe2^^+wLby_yvuG;$54<-jsg$;*dz(Aq-S2lT2(&Pv#g}OAr2^0kX*LOwJYC5^*vfVptTFGv{%YMI;fTP^jH<z#Z~5_p3uHyngRhV%<jvnm}Xe&G!r;$tLlK!$`Ey&2;=sBrcUpD1v272T1H>XgESAogy-5l8O=WR3Pr4>(3AZO^1$5q!y5x(u<JipW3nnkiAGIZidh#moipI(KNIjpq^Pwfn({<VHTORqS@TM;L;)oZOz%I^SN{ZvS`4@Lew<n*f*zjgA&f~s}b3JY0P1xg5yf=F8*9qTI4HA*c*zcVY&vYZwa*T9xi<sLgR67J)vnIZJ_xRVL8`Eb_WU-Zcxr7nmS(coBo?<Lx4-Tv%){@cyT3C+ISi5ge?_xsJAj1h$|SFOzt(CKHPD-5*m-R*_}(;27qo`MO*Q36P*FA$mxw&E>(w#(!>$gRKIs75v^g`i5a6VwJli=uH$l$&?ED|wJ?x!J+zkC&p&;E&;=O1k;$Z$&LqFB4Uji+b3qcmg<-UMxS||L6HHb4M(Lu`M{b*la_Llg$JjQgg#(h~%5Kz}f4LoKI~3#Ql1W*dTw>wVALT*qhO+AV&ft=I*|RZo@qW)}5$%Rza%CX%C?6u$79TavJv5;VR5#-;BN-~-PK^R?Q_aeVj2afNG}S)3Vvx10wIZ%VI8uxbNwBW=rj}bt?s{~9wxBQn>>l>SKSaasp<x>^9fp|j-9<0{k-nU36Vxz9^&<tFLdR$eI{{i2{t1X@>!^$Ab5FH7bV8isI_t^4pAx^+S4727o7`sz+s;7ojH6DoWu7vtiFOHBo3zh4Al5p^)upyi8Pxju?c}t)nWKTv^H4nGX6&AWt9u=CaFx({zEkm8&J75Ehbp*`PDeC-ue)v$Q6+cy84`Mlo<|bVHrzyB+S=bA8X6|bna@_s7i<$mbQNkQa9hn#dmNK~LA=H=nmy42@!&E{FKwvl3w!>OAZnl(6NWGc)za<YPv7+5k%n$VYcEsNW(On&fW!U{6yqZ4)oOqdsAGS_ca<UVi1LP-K*uYmMISG`6AdpG&3z6zCN*AH`k$ab|GUC@')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_maximum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
