
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import pos_count as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~FaJ8u&~5Wd{Qv7Oik14R;v0-+G3NTH*kiG&126s1KVC8d>y;u<On8W6vLzd?tDQn;n3i=c%o(|`~U<6UzzH;>)hvrV(vT;}FxzWL^{oAakp6x~kFSEfInq|>D^yW-DeGAR<X`(<|VboZbtm0MA}WM-KPP3$u&W!}qMrF`Bl7m!*rFGuEaw-haY8(l`K_-Vdvo}K<MJM--HyV+UcPF0cB(W^dL0RxEj>+mt-UfwU?<F=;oYYZaxwM*Rod|;Lgv?U;_>1~&$Q~R@UQTw-{!RM-3uA5~?ARAKyBnAU8ctO(x5RJnT%}Vd`4cKj(WlMax>jl3{O+e!X0heNTm;S8<D%)VCk<Twj|42M@O^>YgeI~V4n&9GG+9YtqWVAK_fG&OJKp~N=voBGy1i)k#oAn$p@;M9*^OMB52dbOX-3Q$w8PpTOUvJFBtS%5k$|4d7fAVN~BQqa9Qd}{+O`WQt3}d`<WCqrPp$PO^Ah{T&+5$a|rODjdw9?R22Lh0Ig4&~BYL0?!yQ>ke$Be<07$CYzIjYIq-Q7BH6l<{-D0MTms92A`O%-{e_Pf#1-LL`~@T5T!^+Dd5BSWym*^64Ge@cl;!M6HdF+&FJB~D_AN|e`GCbQ}!a~i5grQ6986&ThEP;#7r!c=iA)dR6;^59=VZwEvfKf)%IMqS!T4H?H!YG|yGy^!G+H^z+^Xe=6S?>>&->^~Zh-XFg%&UTK*qjz6lJ-@hkI3C^n{Nd&Cr+fROkGuDuwO$<VQ{vcjNe2jleWT5#X5H%=C80dWP?i?AN?e+D9#+L>zY-D->Z2W64eWBD`cmm1a=z>+x*8PYK|Q%#hb~UDo*)L+=9JpzYcc*qT36cPI_WqYdF+KpjuvxH@3JCm%_DUwa?+)*L)Ls`k#p$6gK{RK;2d(=pd3vNt2gx%8jop9cxvrFC<O|Ope#BWNNs|PIL-ctek2D2XMTrGq5<;?_M^l_xm3geS+QKY`0aHTQ_LdAe8m#kUsaB%m9mNUm*Th_vi#FSsN*D1*o5$ghB2DBHlPX<s(L{(hu+`dNa~nIX`jzeNYv`<qQ3(SJs|EyvLDO4u26m?^(2w^j%)}&0u+ev?3A_PieA{&4K`(`Lt#yMDP?l@j6?|Gobx`WCwvC5)p!%Iksn}3<s~SqO{x*Qkw-XVVJOzjz6$`W?L<L=)p(Mv2z9_wS)PJe;-%gwYv+6!U~OjaHc{!gygrP|6v-m>T%jf2mM+S!>v3@%*Z2r6m^Hd{<ICH4dwUEAC_H3|vlSe~s8y^D>?vOOZef?!+!nc}>x&4kc^QhAKa8u6{|wDHQp&Ti`VSE-g?|BzYz4#')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_pos_count(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
