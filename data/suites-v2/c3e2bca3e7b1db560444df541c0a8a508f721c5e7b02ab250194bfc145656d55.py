
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import max_occurrences as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02zPiqrF6rXm}{HaMcX-!2!8}J|&F$XV#;8pEGC@6@wcoPX8gat1>30}Q;6EA{apdYB8V9^g@-YoNW=l|Q8N%8Ws$<Dqvzc=sy=4!<lJI=1Q)*olHH7U1&WI*~rIzW0r25VBl*McwU0@(oq&la$_*cEq+46k<ZZcknU<f#xnk)Q0~lU;nWBYiD%AY&lFvK#^#0RdL!o_GQ!z=DFWzX?}B$|E56fV>5A3gjW&orxvIZSffYirjJoT)y7{!tLUwdnoz_T=8c)VAyXl6s(YWwYN3n)!F*{>JqMIYZ2vhxbbIAR{Sm}c()?(TX7^W;aq@JH!j7E;!rz+){u(14bngml(28X#kW-~ytpWk?gT@k;*zY&W(U>Y+G|d-gS{mBva0HCQ`VFTzG=|p2r0iFNQVIFxG8Jqmvz3C%$M#rMIYEiXF|<fGy$+xe)&w6|A1onp=P-wh~KqhLWU&48e$a*LCnWC<^#i~=T5$JpITyqO<xdV#ECrBsZ%Y17{+3;H^EUnvz1dmqMUg<r_jSRA<o2x7%s3{{FroJZZFJRdP|zbZHwB~Z%;H_)NGW=;N00Lqo^-5Oy<Z%5@U^IDJqcEs#=&;6%+4G7<4VggybWcxfGK3oqS_rS`V2@z0BUmPNYLW7QfP}z@lhwR}hpik|m@#5i9~ZqsBhcM3NI0U!ZRr4r8R9^aPRq-}UmLq_jqUe4#mt&2ITICN|zF+CiTMfwST|P2?k{Hr?POHiItzCNb!js?t(Mmkbd~XG18_Vte)Ks9t-drmhLA-`;2{jm>S<CR_>5YKMV22&ZC_`YH*TEFn#*lZSMAvs)~g%U)VF+Y4u1|Bfm3_qCwzYS3dWM-knX<-5Aoz#QBYM6OiYmqtN7-@&z>Qg}eCBUoUxe$PyulUnL<@{0L9f+FxkdQ-u>wmK?p{=^Pi)lw1#HP-P1|LDLKGZa9}HRS3}tb~a!%RhjKnKsrcU7||)l1~)%Q5<@XxH2>lUq`4aZRuB<KCq$ovL?QK@xox*k$J&iOjN%~VyKfRe@x^1^u(FZElrzh)wLpZ4@y1A)?c<!#}4j*sqY+fD=%eg<|Rvy!P*lj`l?6DgvLNmp$2CU^~YQgzsr~!&sM4$GGmFnk&;Iy$p)yN=7ul%Lel2akF~|{@s<r&;>=UoaNWLrO>m^G27I}=@@x3QCYoCMcbOVSHrDQY8`Q*;a6+(kSCI?U5^2U8zkSDC&In{AqX{dF<>+n=9!Xv;RqMWyPN}Z!f?m3|db>#dhe=OdMTlt=4`dTSA2G%B(l)DdPcJJj-<z_A5*km^HDQoK*M{GS=zshP{A*Ey*_v935?+W;aGhklt!5=-rx?X}b&sDCP0MXn=LW0#q1r(mSUeMoz~RJCrWTMFvLcfWv!+D8y9VagXpDB1<b9Z9=Zyhs#F$+T>%TM$R<@roQ;wKYlbLc>d4jmo{KMlnNc{)!gzkU')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_max_occurrences(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
