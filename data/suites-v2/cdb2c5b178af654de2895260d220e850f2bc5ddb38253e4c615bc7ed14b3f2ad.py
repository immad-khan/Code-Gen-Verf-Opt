
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import removezero_ip as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Q)*-jKe6otsJIKzPKATAg&5}>Ui!=_P8OwiyGiA!SC2Ynf%CX<YB^$UK0KjBCC;ztO7!jrvB-MV$_R#o@VCel3gbS-x|_tdRh#qp=UzP^=n$Nlk3);Ahkk=TjEZZm4^Zpm8my%S|$`)brkV<QrcNNhCaQ2etIZ8V{83`r1f5kn$M|Kxy(q6nJnX=Ar9?j1^c@qpoO51lxpror57)cLLeJa&u@8WvQ|njwytt>;f_CAPL29xVrj(R(t`Zhh-?YVl8)Fwdw<M#YN8KvC9UxNjTAyFX$2mU>{}+%&}j3_cu0Vg~nUGh?%D?HyT7+ta55gEtGA05;6>HfSU660-{kPoP?G$j2(KarmGQVZ_p$d{Sw*5>CuuPRwEnp#a}=IGESNi*66Kl9v>^Q)tvH>AFX?ZNpxVYKwX5<e@XXxz@r1msldmt7OrK7pPhW`B(^&lc7-;{Pa1e`l?`tvr#F)hI~<Jnm%y`q7UWbG%H$fY%pF{gt5QOA&EIKnC5~jV)@p{Ctk}Pte~i=LGo&7{ea%jSUN+wk}OKGT+Oqpse$uKt_^uja1$O8&KV}>O$n*JSA^eSP&qD?iHbHOFck((YIT4P$Akk-lpd&U^vKIO9eB;bl?N{k7hV?-q2*i=w_^?L0!i%hTEL-IuTYKDaKh@sR8DbjfWSpPoQd$LU|Bkqlsbep9XXn{W{)m`s@hsw@K%xLI9VAwz94u=fW2gbIsUkpu()SI8VNU3&zua#1yMV$h_-M=^uaQkVRD2l<yQ}M+U@dYUeCa&XGK#GLmZrlmI8?gss7HE)`;$%e@qI@iQBrKPYK-%MHVciG)vf|Fpmv0H;gK$;IZi+cG(p!>a@ywg(6kcO6>!od_{4`NzTh9&N$Uvu(1AG4p-b{G1$^m2HDiXqQ=;EfzD6?_>1-DKU!MB<L{w%u=hpCgR||j-mr$TY0jk@72Zl1+2(NFjgK$<$#))&CN}Uj<2VhMeG{@~TflAM-RW@qU~K3}+?LkIp=gt&D>!tV{BhcBRvt;s%y>VT83PX~q!B1ldUr>MT`)%QK^@GxVzLR;x-Qfb2B$qS@n8ELct9-(X?z~ZiO?T5bY~!ab$?hB_4<8RdS2rI#2X)nhv~M@7XlqYJ|j?18{Zy@Aqu1~SPFcRB*~DDbw3Q|U+9>0$8<krpD8+coBP&rk`PpUG16w*Z{!OQ81odxU)xfEG{#5%b#Gs}Au&1X#9Wu!w>TnXXKXf6#zZ4WaZBb=|6%71KGjuH86+)#v_SNQmH0;hb^tF|axX=6-^4Mj81Pw~FL{-N!XwsYKD#3ppNaJT-j&|V&F`a!h$BK)4vk_{w2D%Ep%vt~{AnQVgEo{KPQ3z<G=~=Xumrdb_qU09!%mO8!HPG%Ny|_N-gjgjwc@L^T~LiQT3`^2(sy_dY8mqtX@u5+R;Dw=-1ev5>U6Qroi6wXpE>GCaKx3vGsGGdf)U%-7lCkMyD`GvP%i~Zr*CoFmS)eQN&b^6=h}?;qz8m*Nv2STRDb2aO2C28XDz1Z6SgD}^t=4h#tB>LTLBD~&r8ZEHb8@!j+09Aj`sfoXgjE5')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_removezero_ip(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
