
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import get_median as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%01{OLo&h%*_WUt?PVRx1p5Kw1q&SA0E8NW7V?h;|?5vy-(1iagT1;@q7bz5KUrfEK8HIlNP#AXEKsT(&#ti`!ooGH_iLz?BBQc3}hPsA^<%A2LN8-Y6HMFfB}FpfO7z_`aLjzS2wpg$JPv_A*{nF>j3EH3mGh==C>UHhcJza&xH6qfpr*VW&}vtK7dmIXF1Azt091A0Hy%m1Na21d&K)Q@!o``M!t7y^x8zp`Y<vafjWB%(;Xx;8i27<W2`M0fm|slneD=81i;wtIgBPG!v)E(k;^b2h52-W`TH6%8z^mv(*%VNiKa!|+em|ibCBR_SmYC<UXjSLh3I>z@~ChMDI7p*j@0N4o|3*`Cw#>$kl-j{7U(m~foiMaP0?1QD4lV{Y!xw@J=}t<)?+jW%o@zTNzqJ6ac|289mXd@0Z58gk;MRk#b?C$#H;fWyfO<2^XIiIhK#417)p<WMGU1U03c@77)oCTb_}JEdMJj{X^yv$;k7f4ePrl*%CKyEG8PLmM;zn2?8*Ug?+VI2v~Ax?@m_RfFAuk(Ypd27%}rEOAvxhbuEX|4qe`jfBeIoKjg-pK{8jT!r)UJ<IH~SRcUMdUNycdDs^V0S78_PA9J>{w0CBD=3N_I&+8*9<SZtH@%@RKpMJP96?1!T84xNPL-=28NF4fDloQpT|Q=pNJdBj{pD8y!@SL1}3?fQm(Q_w*cf90rGBW22Lf8svjs0h>(7Vwl4?x3{pxCTM1)go4q<QBl4h!VlPTb=?7iAc#t<RJdN$fG4tN4v@#I}WPHrJ)|@8qB9Bg6coM_-39sU+~3K{F0e#;AgIyWVT~iwE+!Rz4e-(#;OeLPVC%QuC9~qv0$Ydec>f5y#vHtQhLX%vsKS(qDc|1NUI!n6HSD%@Ap&?tsu&19SjtOD21u-3INoH3FXy6>R8wfXE};puRD?{$+2sivK|A)l=Pa>D^Hb12HS~hu|F!3#p`9IBoy{)kua@-RSHii^4Tm<*GTVG$SOoU^@M%gMGpH0ZmU169Wlf8%0OLE_-xnn1)><Pjf>(;l=}zesq%!_MkJy8T6QRbyB0N(H`!J$NK#WLS>+)gH|Sn3hGL)Dtopl#m3g^0WBGBs;f@#$N+CzUJ9oG-DVN1urF$6NY@~Zw?JL;0Y))Ui^}g^?hgr!1_fh9*PEo#=(J>9mQ~Pj+tT8ZxvOva<R30d{?|k^*i>VdHXUxyZ`~&4T+lrTx%dNF*BgvEUR7o%_9g=;fijmg#^wGrqC>`n|PgqXWvYvZY3C{ni-pc+)Em??G))TV+J%uhioJRbLNx3?9Ehx34iTl(p22`W^<*7}x%V>=Cd*!LE@*(pnN?I(XIaifz_OI^ma@+B^-*v2W>9BL5?>g{X_Gk7dzaeydn;>_<%bie7bJTp6?B?tjf?TjrD<(lR^~;3POGdG+E_cr>w^yX=DeCG-^NoUr^PE75!=W728INn=v=)Wy&d4eg$t`|I;Br^GV7T4tSP;JAEu%QK<+jo$X2+F!CbZ7F`MF*-$ooYlmwc^bAJdkj_<adXkTBMG3n(^ko;xwVYgN&44%pPN{bfk*zTVva1$C7s%K')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_get_median(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
