
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import first_repeated_char as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~dhUvJYe5N}%8*aU?lx<T0h!NxR%Hp)L~;)xbj5J(@!6A~|OS2|eNjjqc|pWumazz5)CWfGqSC#fCVcXrY?TU0gj`Fy@Vzq_+@+R0=x>$y{lzJ@cT(WF1mA~i<J(Q%!RX39^W(Vu6P8Oh5;vn9&A)B4ih{rYXMv)?^9{N6k2AG;@mAH#@gF5H9CdRaP-M8B?7Nu}yp6-El?>w+eP$V)C$ibmQs5<YBJnZC_6?E+OjtIPQ=5U}YDRWf9`NFXh%5{e{V&=ShyJBoTrW?dCo)m0ktYn;j84&d4%rjsIhLy{auwnY+dur$(UfN}Q<BI}}Tw8l<RV;#>N^PfWBgqD!xrf?YI!k<u?-0{P`jy`|<QGm^+kZnR7LKowvEkZ_w>uSKGgUSmQ6G9}zHU4M8l4QK3JbIjICuAYFG(K{vZ(Po`%po+4#ZX>`v%Fmuvs+#;rWXo4QE^N>S3)&G0=)rBH>cHlo~H*f7h1LKIX2!OTse5XN8+loC{&XXCM?gQx|E0(J4!3U3@s7miRz!sm=7oMJhDj|u|d?!+O@g?0AP>qm;h*-6gOtuG*<B@Dd{frJP_tXT*URt0!u&5>0o=Br02BeK<msr2O<Lgw;J$^WC8g}bK)is5;*S+#3&190-*cP=-t?lKQ|EN(Phl13H>eDI+__8-M$tv;=V-BG7E_QfGKC&HP5p7_>QtkgboD3f6gwqCh6LED!xyta<zbD20Gc^^l}d`8?z&RnfhDUK84nwQt`dQjH4)1HNLLE44Cwg`xNV<nxeWwRpNq^Rn-Nk2=wozpss+{ybHsA9_?k*=^RB_VswvtaOfT@Iqx{OXE}U)Uvxky&|H%5iKU3dmWfp^oXL+r3eM{S99#-wmq&+Hyi@)gyK+hLRN=u$(_mC|nHtX79I=Wt-bk{27J2TP>V89Y@3IilxKR8|T8>gMUhS<&N&1*_orVVU!sh>Bh3zD{trJ~5lc8eW4vKP;%={p(+wyDZ_%}UJcK@c@u?&7ntC>CKtwnbm^XJeOvk~os=A!Z)L|*(#3X<8;45UG5fdv&PN&Y4zYL=uCZ26@4ek<k;dJ6q@J~g79v`7>kn8S`O^Sp!3q8gE@?>p>6k$B(fk1jm@+JBJm&@2')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_first_repeated_char(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
