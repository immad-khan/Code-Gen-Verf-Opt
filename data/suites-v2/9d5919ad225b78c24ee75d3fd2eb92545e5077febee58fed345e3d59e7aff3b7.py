
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sequential_search as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?T&2AJ&5FYQ^yVzckLPE@sR~uw|%}-FGNJs$$5`+vVN60or7EumKFxp`8Gl?8A;xTeULdrD<9t0kM3opP(yh3oMYNmT<x~sdZd&Y;_-RZBYtE=m;d;IQk6h&vd?>hO%y@i})i$IouTm~`%@-2`JAm@P$fLsUiX-<+k5YgGry7^};WF3N$dBA)D<N}auKvsZ!1>{R0R{{4~DWR`Q$WQ|6^$7q`xzB;D1Nj=B^?)pw5_(k$5sVzikvKcZ|7s&yp?92&sysN?3=sI4;8JJd+vz$P0yzewhs3jd{$#Bx3zW(J%jeBL<^<=-P$#fKvI^vE$+uGFgZU=Wn-^Cm(cc&U+5@{rKmT*T6BS?2y#1*g;gH6Ox-5xhCnto>l9NDA2}_~PvTvyMM?y8yG8N6iGPqpD9?7__18JE>t1QCGg;XFFbCAj-(MIM>CY>C-esQH@S3XjkV^(T6-62gp2c$`EU@l|>`=6@{gg{Hq2nWQ;5TJM_7pEz#_~F3jhsgzo1gj_0{@UYiWMwFbiJZCE5Qo*2=(TUNF~U{^L<_TdA0sXWakS;DazI-IctYC0`{2e#x^q44?ce_G(ZeU{!p?5|<kzQv#+zx{y?bXXUD(`B;`EpO&Hel7?B0*J9;OSs-#y#-;pWrHACJ@i{?_+9J2!v7*TD_W_crZp-tf$E#uyuxdJiK<I;dnYb2?B#AzH2)OiWsr9jVLII=wf%5;~|@a|v_=+Vj?^T+6EGT8v6m(@0Bl=$*HQCnhg7s>9gm-e8Ry8ORA1C1EBI9BnLsPD9>H#&1n{+sY_ptoEIHS<0bTpdY0q6m2Pypwxus0@2|*7MyCSt(4+o4nH{UtV8R*4CO{BWp>zx0J1xsF37fYHnOeuU6i)dngxxrM!Hlr$Kk`4#L#Jq96{@uDuR8KjD~o7JElkHq<3PbumlVnsm;M?&PN_NLjw(=JWY9)h4{fqi@7=>)ovbmItv7zsTkht7GOTGpg`wA)eqjN9(aN2nZ`adF~JrKN=G<Yht(sj<}EqM6V7kOjtYG%ZNjv>2xFt8UlBu<@{>`Kzy}&LV>g&Mb1;|oT#gLInvXPJ>9}@}kJRRvmz?fP5Pas(LC$H;E63!v%f0vKX!X#(MmZRec)R?tH0NI3{$fL3ze}cUT$eyzQ}rXCBwTgMU{2a$n3({7W@PzcoKz?uAh(|^&XUJj#wjGdY{pq;AO`$7=%nku+2i8q26ZoDoU_<S(&<^*5Wjw0mj$r6tZBwhThw0fdmcFQFo3~C+B)yw;~358iYoWT7=5&p=0YXB@1vWsYuX&H`{0UPnOEoAiWFB3TJsR-yo^`2aC%iT;6XxqTJWmuk_R|>PR*pWiwr+J70$-0E!0(*&l?1VBjnXjPY#f$?|N-T@0clK#dW9(=A>6)>;d<L?nS-u0n;;4K}hwAK497#)U-d4+L?Shl#hRZGjNVt+6V5z&6|ThpU#MS?Y!*sgKM*4^BvRg!{PSIT>CmvEvFV)e+ChO$51YgPJdJi>*~zK!0~W4`uz6+{(0lMFiF|byn=_=f4zrqW8ngmm-)|7K6>@j%CSl;2#E}tBHqH-EVgGld~rexV{`Q?GF=rW4D40Hq-eSwu}Sq)usu<(;!Wk+W%-OM-fj+UPRJ6~23Gma@BgQPYVZH+IP*W{lvT&^>WT-Yd)JB7j%ryT0?3!M4S3Bj(#(c*L;e*~{|6XP{o(')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sequential_search(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
