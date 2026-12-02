
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import check_str as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~dhTWb?R6i%qQki=Ni)C*R0L1~LG#voS2>c*tzMKEBkJ`KAhg}}0lNR$ftq|g4p^v^i6v)Oab%w#joQlG-kp8NUEH)nGm77B&^jq@V^`BC!1a60*Lw0JI$z3)*pK1vU+41%xdeQDSYf(Txh*<iv2(19C<UgrQbYK-+g?js1W6!Ut%@54dGIi5|U*%@-&aj`&6JgUyFiD(!LbO#mIQ#>?yVA3lIuRiQ1u5nsbU(;_o5CI9a#m|uu8e!cvIlT_2vRvrh4l)O&(+rp5NKnE;hvcx;>1G7>3fxFJEhMa$70Cv-1W&h;GJ%3tuzMsh+!obzl}nw`tXgg;<1^K@;Tp^R(GU|ivn*1@yg2K)JzPppNTQ7H8hfUf>IN54AWK1CiE|54?AzS5o-$~h*yWZZx%(OI>eBq~IJg1nyfE7TCM^NH*rw{Su8S1Q0uC4q?-UScjZOk^X?_)?`6$8D1KI+mfm%ntxw`!20FVR#kZC6k>zXJ3FxTW`3W^mGmByldg^7P6clkW$qp4k+E)pvHZPiF>=n~sniP7&M_&-Vu9+z{voKkT^sv@C~kj!41Xd0n@sZo^QHfK4&gZ^uMZnA8a9fi${D5x!gAXyz(zkSQDM?u{XzLUzM(r=P&fWW4W`7+QiZea{rirY$9?dkH{#EM_{NjH6~cJ3{LW<~@p?qQtB8(D(2g4MUE$F>k$pchr}^wYS1`emZjl<cY2>yE#Q^=d<YIjFl<+pudPohMdsM)ZmCbkjL@vbTm!z@mgNE-MNwb4$^H+T`&jz^5z8rZPe3)e9YZhAyrGV@n@VaPiCttE`(}+dtwhEbbt!<JA=Q3iG}neIC8_`XG6*F80C1Ljxv)jJ4wV1znna{=rj_i3T(x)@*X&S(+Ca#P&KhI?VY+GB2RZZc#Nj8m*)PPdb_`NkD}^Uhst|CQtRdG|iIbCZfOptC`?FYsv^kN}*^LQ95C+VY=!-s7U-JRMK`AFc!QLafM+JfxnJntusuX@!x`-<#!tXWZE@Qw#w0zdJb97Ta(!2-xU7<Nkoiz')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_check_str(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    assert (out if isinstance(out, bool) else out is not None) == expected
