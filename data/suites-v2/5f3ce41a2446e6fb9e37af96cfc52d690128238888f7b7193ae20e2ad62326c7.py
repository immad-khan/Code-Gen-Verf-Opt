
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import max_subarray_product as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?SO^8%S5Uw|GcGj77cV={yHIkr^!HtLDQ4$D)f_eyX5kb()20Zw}g3EvqJjfg*8t~v*5?FEyIeCx}@Uny)Jb3WnLD0i`5uOAT%x+}!vw7V$ue+<Jx~Dhm<<0x4?yjG&zN+qdx(EOtrB9RM=fY%h$<<x{@8;%a{*StVdQ=~>x5Z;WRgX)><wQAXLcOUKmwr`Att%=0uA(mYxTu~Xds0g2M?Es19}#V+*Lp=Qpx@Qi@JAI#bcdOyrM_(_t<}3+4bT2ik2C7-b#a%$;Co>aJyK8I->ohkB@az!5$&44N)KpXWPhrQUhZ%8L7P7~&W)HgUNIy4`_$cmlp8T?{6pv0@;JZ#0B37<WG!R_x(m)bD^-2^3|yzye5$wA2Q9zs`loJ!KqKM!Q$<1tLBGqO(26MK7||{l&gWcEq(-V<&YFJ>JW88toiPsl!LNGVs4i$-s(wQVGK(B8N03?%I<;GR7DZ6e-|BYwPNU<N=FngDBP@TDnAxU?+1V>46%jW52=L3vkXo@CA&{UqoeGK2jYx#UDGda7%5J+zhv6iQZiL|AGoGU3mBKrCk<gJS8e`MLRH6ksk`Ka>N2_+^^ftkQ!Z3KRCNNEtWGZH(#!hc4hW@l~34Jt-wq0`<#Ub~6#AZXEFN3#Qu&L3KJz%QE$`{~En6PFWMh~ndaH~Pl*D%@&&K$1(YeEUxvChE3h4=&~@QzWrJ__+{WfyE6FVzre3Wpu4Q&(F%8y-6m4)AP3s6J9P9D@A@c%38We}g-x6@qgR$u`&Z)OV{QwX7*M*UJm9wkzk7h+ws>{!MQ02AP^u*XqZy)P=}znXho5A=I4zjfjPpEX}(_Y7CF+uW<LK&?-1wqP<M|DVwaUC`Hwy?^sn?EAh+MTuOO)kHq^B^q;>UR5{GpZlCbumr_IHqfm$9kZIueDq#XFGC^hVouG`qTU5d@f970;MUI6-du27@ST((?m=HF};Zg#lyxO;XV7f(@YNjiZR5NUhk8|}JW<p;jMAr}Ya(J*LTnlI7!eypt+n8wAw4o*Kifzk+<qFpnY8FNidRLux#5Uj-0ZP`lZLkf>y7lILQQolS$hPELE^jy+Ltu9d*qfebY#b&^99fW*gi}^{mUf5?6Yf^tj5Y>EzAf&jI!cUTcX8P4Toj{glFzX&rn7r|L})X|6fOM~_I%1f?akJXF~~{T){NBmrRDr_8?ZZ5W)7W#rdVu;w6rkde&N+ri>evjz`r$kf!@yyiq<RsLcf~$s2l|Zkmb{5HWVHEhe>eFOVXOHDob(-|NIoN{9w*S$n<KC)QnkipC=eGFkQ!V`D%6xyoMNA^YB_RTjdj9u3MTSwoDQW#O50neITAIj4#8bW`}CQa$zkI_kV8V)_iyFSC?TmxII59CGYH5Q^}_7y4~)xBe*tMbaamxlZ0<r63)#f<7qQ|aAN$P!I3NPZjU_#&EWb6W0@GwXBZvB=?gS%Q3VUiUcxsqf~!%{gTS}r-afreu;=#a&wi3BR5yePZ~sx?<n}e;fRO1;+7G(pMD_gJ>*wOpVvG1uptEh9rwq45y<^SDgWnEKb8_D0-PAQr{B1u;PL(Ky;`}B);gbyf0|4M`?Zkgdu%w~')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_max_subarray_product(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
