
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import count_Substrings as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Q(OKub~5S=8D4+-QqAVP$YARn>{<^H*|0f`79!G={h0TK%~Sw^tp2Al$kL%<bS=LCHVJkvd$`q}NCpadkOh#tGXuU=L8{NrFSIG8)1aevO{0gU@s&Ab1+ntYrCfYVw0WdYzBjLxm#uj^n;lB8*t<#|z9Tb9)f`#njsys)J$@+?gZR7C2=_`bygP8aZjO)y#b#7-k({D+u=uPos!!->$uD|Ksh#C=ulTVnR%10YXqG$AT{s@9w;TbrZ(ya=YSAjIaxZR)oOI!ezCZkwf-g>6newEijH+n{rWG&7B{^K_`iu>Bo884bAd0A(}}rF5?iipXtJmKTwnBNnEj5~%tobtGA;8E_ur8@nLErxXLZvy4Kj6cTb@`dxbf!jGWI)lC+<wy>n}o_Ig+uNQggq|J5!E{r#;0q#>RMcCA{+~SZ_R*P8oYj=3M;^xrUp>UD_P^gK(iIR+mTf2lf#ik@IBWs0YVpmbz#p?GJ9Mu3JsohVf0qGrTGOexs3yD2Mjz}#?8GAGcCMpU)+bAfVvqynlA^b@-SF1kKMr}xf?3mc<TIMwMLks3x3zRF3MhHOFEo`9e=&cav=Z0ln$ub-sN9iGoa1<Jyvyxb{HltD8R4~Ka>0@*xRcFJ-H90<DX9<v!30uXbtL833FeeuhV(2qo3yI)eKEr0x{jXI2mBP5i+7Y(sGwN;Aj2oBght=|>2I$eCz;jKq;Gyv$sxKHF7=w<G_BJ?esZ}uV#yE2Fy$4)yS#(u=SoSSIv|L{F&!P!TZ@0&S^f>;Cr1<NESa|nZlY6U+avr@Ayonpf6kbqfG=k%MB;Tzxs-A3NR>{yIorCJNH8c+q8@`}2!TIYy%lE5jji+9M(vhTd5cKW<OFUv5YTOX2Ogif*Ra!-AO^2a`6q!)Kmu;iXrDUK_BPRO&@g>vqR!WG``zFH}lfY^dD@nA+1H(1~gcWaYNyPX{p$p)*-ge#c&%TO5>Tpm7wu{Fc;+P<t7bh}qJ+196db)YiL0Z$Ty4>S!pEF`XI#dT3No{(nSKL7l`)zsOYp94-FoBn>?@e+21EX8V!cJa(ysv9~)cMgs^E$gU+S4apO0V+VOC+V1yGN~W@_AVTaoEc9GSi2@wn~U^O>e1Fc`)EzTuG(MDWX7r*RLA?`6~pW&3B~z)+~roGG>84rwIlA')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_count_Substrings(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
