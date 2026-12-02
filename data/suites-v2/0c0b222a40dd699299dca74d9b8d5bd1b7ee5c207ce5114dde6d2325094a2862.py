
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import diff_even_odd as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~diOIq775Kak>L+m^t36F+Acoo7yy5j^r0gG;YT~6R-S6%f>8Rg5b$Ro)k*<|x$VtF)g&5S;NcRHPQ_v72=pI`k?DCw!}5+npE!SN>)NA%PqpmhZ;`MLXYfCWdpcLgmi)R#n~AZmr$;e-HRfJU<WW&4r(HzUY*Pgt5`>7aHyO{1izGG`mlu|5d;abRpch9F(AKY%nTKGMpdFUlc-dYTZN5zH9z6Hq(G4k<S5fh2Y)|7|uK)234b+N7B6cHin!y&%n%BYHZgr&EH>J`JUD_3naTL2ya%o#2XKMQ}^7B)B2CCXzS%vdj);BSVAASBSylj^Li)f#8wgiQospGr<eNn&1_04H<^eeG1D6U3aVa$!?t`5S%0{dhk&jLIMGA&lYOqotENA+Nkvy$xLXJT6^SJ;7?jkNniG<O-w?<P~HZZ@@|!eC{~IK{A+llRF^%uc}~EBCB}<|$<~r-aB9k&gb2Q<mwv%ikemE!rl%IBuT9RUjQ!KEFc~r|wi&fzw>2}K@(1PHD}u-rWn=)SKU7@7;SZY8AW3E7UO>;zbpPmm8+l+)nFEHa`yOu%efe`nKh6tVC@`wT2X^BA__48{#>ilcpIN<E)jE`*ihKq8wxgJH**L%x<|9LsZW|;s=srA)a^3_P$d-I`NE|cXB4dl&V}eydNBrDW<Cw|p7uTO~eT7J*o%yk#8T9g2-pLu%86&*R<o(tWlqV=1bOhQ;hb2r_TR)tcuHa9HDM$(uBQMux=3ZY?9PutX!>%?fh32y+tp(aCGr-UB<srIl-qVG5`;ogQY-`;BYCi}v(5s!~8XvWhKb$>fREMhENSz@og8GzHyg?*0CB6UMpDgH3;29gocLKSEK`C!DMoouK6FXz*=4t@5U^~;d<-F6Vgv+3ofD-N!KOd}i*PrnMUe`WTV^y%<NLxESG3i=tqkx~`(ovDkgB-)1Cex=eBN^%EPbRC5q-HBOa+7#K&7q|qm^1|WEX8m9q^;C|8RQG7RCUZ8EG~?Y7{LlFi%8Nce#PA5N+{RbwWLYV^T^L&_=fds#a<7Gw$~U|YG<gFv>=?+A~NA3MN*KN>l_DjleCIT-qOIeF*DZ}FHcw%I*C&>R&W$)m&%JGTY_7AX*jZ+KO3|iI*Iwj{Y=k51ofk@1eja6JWxMz3bxvrU*p2%{SPa(od?}A&<`5lV(=RwTh53~7YVa(+xI$MrV+tR*?;ub4)?C{Tj+4FNwVa5QrkW<PdaV`1te>;Zsjg3(#}2XphrVf{A-wf0E<gY$2&%2j!lA2Yklo6J*{~H)nkIC=^oOun#X|C*+LtW$Xn+(kDpb>R$rXv`%FQV>xIZ`0G{4-lvf5wK~bJCl8uM%FP&-<Zm}xNm>#4hoK3&He;<LF#(Ln^a*q47i3Q`n|4f1+Fa')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_diff_even_odd(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
