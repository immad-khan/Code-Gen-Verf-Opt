
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import max_sub_array_sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?Sy>1gh5O(5(oO4c2D9B1AkSJ)7cmN7Ygm?rbTAHnhT&JXmf`WpA4yb7;cmS$Y=~93rikw237{?II%?!8qGqda6y=}(lJMY{#f8WfmkN11M-rfH3YVq+jDMbEvu~_6+AlBe(aj_V~(|iTQdLhPrxWXTA6yi~RIX(LWi{Kfqq<g628hlMbB&BFBhiCb3SiV)Rq<eTZ0Fjj|^UeD59^3&j-l^XPz-kH#Gp!Iop(Pva_wWk!w)nj|1aSi5Cy1%Gsi`9$l!~;DO|4&>Peua-H3w~%AZ8$bY30`$m~Hs|ZsARJ0OC7{hed4E2N1&|RB9i@Y4Hm60>o_)Uy8-*35fF|XzEoVa#VF^r-jnI()3nDsorHRMftPRZ~0fax(`;}gSQ_6K!89{5fLCKMewzW2y~2Z^%^VDQiO##5GrB=_@oG~nu?~{yEE<axlV*s$Oaw&jN~3@^H;PNnpXG*QpCUnSj83Tw4#Kx=ax0C$TttNE|%h}!;6r-wIh4W3&%<6P$38Wt9c|N@-Mg%E4X;HVDh~`z|Uz-N9GL>!FZqys|CW#&22f#!Q3B1m%yTtc14f3I;R?@b<?UU0G)l0Ut<M8s0yjp&pi1eVnOT%TRK{nYJtsUBsUWuMCyGcFz7}he%|hh!qsz@_h}Ht*2ahi&&IBzZ!EXc<xyBQ<pm!y{4+H($0Hy)PQ>2n7mtru|6OY$w9XZNuICmu4hK|cB3GwZGEYR#379$h&g?1<QFtX!1mqdVEs;Q3RfSJ{sGhU2Ki%-r(5vO(n42;krpl#zF><CtwC0IO2os`|VnxFP57<^XGts;DWR8kh$oLaELtM&cW|^P7nUrkiskUu(<9dnB#g{xrNi%DFQ`nUofRgFzP<E78uf>4zEkn|X8lE52qSgx7nT*4gbP<eg+vvZs-~(0_oFLNmGH9aNhxhWdj1b}$BQ$A-35&2g>v^5DNyeu!(SwSDY(~!A`lVpxK*I`el~#|d3lkW*y|loX_iiYLY~C3fc*CK+&{N)H{D<sA**=pZ)M44SvGAus9<Rns>rVbipBdUW;BS%^T}SFpe1@$kZZ(AB5Zgf%Y)1^+^7)L~z|#3FGbFBm!=rrXU9S}*FBiOA>9NzxPdD29cC&N_okQ!hY)WwZf%YXk(DrX8yv<gXGKo+rEo~RwBOddxkMEL=TeC}>8-?N1csu~_bRi3NT34g5sUxfMUSE;DX>vDiwM^rC=l)^X!Yxl`bffje$Xa8y^13k9Sl;h4k&q2DZDa#moNW(xUgYx&p*;+meh4}?Hf0UXj}ECbVJgG^^bk5!8pfrD|6+^>Z&pg7r``VDs~rKbKaCwo+3kcxN(9<iwX(sG2-_M=oNcQOpj5F-Gc}Nmp6j&w2hB$_T>')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_max_sub_array_sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
