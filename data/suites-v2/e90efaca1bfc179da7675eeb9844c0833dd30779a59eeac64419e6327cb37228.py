
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import upper_ctr as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0=~+foxj5KXuVczKW#xf4*ayu7H~5pWX{2oTt?;j$D`6)h?R0viS*2$mlJzW4$D3*P~c`Z9l@Z|-KZN%!u|CfS7e;1iYInKM1zr@K!t*9n))^{o2Zt^PT!6Xm0AWuI25KLW<XTi$qVDtZ(p_-T?TF%sRQF7WiqMQY(sw@lq|)8oi?T=K*ZJ%Y!lgpvvW$xBagKbea3c#h*o+n!gi-}DdAdbp)c@cO3wf$5px?A&~4VNnb(Ns;B1)irsYw!wvW6Uy-x`4~OiQuY&{ksYTs8ajT|q2dZ=;CTbN11_zSWqkKe&fbu|xf8B!;n`1H@<T3V>>&?0E(zu^!`f1EFaI4gpyWPW+Rro7)=m8oqSa(p&MMjp*Nxa-)$S!7fjD(Kg=jU41sV;^ENC^bEf*nOaNVG7c)1{S5P}Rj1Ci+vM0o~CZRZ*FswkYp#hxB8jvt0F?{U654jd=Z1$dTJw8LyS=pm6fsVD|f);zRJFE1~>P|nU;@(bqdm0KW<aIa9ZKj~X@s!#c6%vR6pW+QIYD&q8_kJi9vO=+I#5z3ZORP)3_!o#oCjC2uEGV5pKGY9e&C3aOBKsPf5JzbBQ;0ksa)SKCcrxaEu;qjwIRbJgqM%n6vKn;RFjilbM0X~1u0zzdnYaZ@1?d(1?mv&)0Tsc-OlLPwOWv!@>L8Qrok+eEuMI&>l?`!o7bE*j+pkEsmqV-(Sb5_G`q|F3}n!#*^fu>x!C0sSWA%hq>iyh{iS%tWo9zxR^Bcik%-Vq{EKe+>6jB_hp{${9l_fd#tpOUsbW0ipr#6CmYw^(^n?h=@jjC;_MdV@fu7e4+{ydz6YCK!hlH06m^$A_$JCjn%B#r-P*2k)b1v+DgcFP{)3Co^q7%+Rm6?Q1g9&(;x0MmFfK@u_h{2mN*!$A9U+@^I)Ubi-vCt*vwi*Ew}*rjN=BkwptcpDs0Ii9#p11NIH<hO)woA&crVJuoXU#z{OOZODj8h*7<}BH$j}#|SH<2~kx3CVa|z35^5`gGITlokXUK5ItPpMATdnhWI--Rtl`0X#*bIyvtBeD*{Ebu`7*h^aYD@#6_};J42<xDO%i@Q9KMI(BN_gH=T1_aRcLK-r4>f8kS&Rz0AxsKAj}6*L}95>sPpVt3*!~nCww_=IzK1M^4sh)2lkZqAxpPO^=k-Zv^R`3wsVlDoUaYhR9I$7Zw?R{v(lLQW?LXA9{U?9WT-!5WA81PD#6`yMYf2SbUEc<x9(;?lDjN&X_8bH8gXjB;DB41swfN$8%y~lV1=X_7qp;SzcMD&2U$@Nu14_+(5p=)$g42{hW7HIOMp1F|3v}oBF92-N-ELR!zzddF=)KcZIDYR2v%7gc}Yr5R}tALPLf}J<{qbQh1Chx(DuvRYb6=6pUFZnEg!7sXb;#ZnC~^FO}`{Hu<3)_7@ORxTy')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_upper_ctr(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
