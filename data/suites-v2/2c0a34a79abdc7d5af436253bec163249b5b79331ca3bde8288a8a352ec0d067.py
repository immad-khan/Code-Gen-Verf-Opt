
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import tuple_modulo as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?SId&T{3?0oPjip%eOHz!UWJ!(Ri%X?VpVPP+7rskw;G-m0@CoJ=iAajzhJ}>f&@@0|01(S3_4ZU%)noHkt3U0uJpY+mHFRp2YwD;7qb4lWtTk&ZHE%3onw^JVPSVOU^v3Zb3FcF8SysMV+lP`q1wzJ^*#q<G#*-g@Fp%_GjdzN6=Sy!!Z4nG-LT@+fAz1-i>#6$t`==hx^M8NNb2U8HZnI}Z4JK;GERDK@(!UA(c&6%a4e-@KQa7qU(>FEj)$m;nKMYID*Zj|FwpFu@VTDE@<``vg6;moF$*8EmKJL_TuZF$I5>@mJ91kGpD6%pHBWg{jt2BNn(|Ad1T(cT?u)8e~+=I9l7u-xU8`UPX8#liYJR#v$B9|H)#B?s9ewv1>{B)8J;6w}FX9`XdV~bMpbXg-RF5!##Q6{V_(<QNePuqULZAW4xCeS)*2dSc@_jq-WWqp9LI7<}lhkNf4GCD+u<!5e^w&8#o3vprmRU9&XA{fco+!SuHLP=6NkIzZBnP`~Dz8gY2=dlCBf2EFRoQd~AzJKfjD|IKx=pRv)c|cSIJuE_iOd)W?h7Fmd+DV1*15WFfII`fh*5D7I<#jxUB^t2c!^xa~<|682XucraGu7qWU>)%uycLzcTiP=X6*KuYbw|5Aqbnavje%XUVCO?uxL8(3dqGle+=whW45HR)`X@on2?M4G;jG-&ih~6SNAQ`)mJU-tG8dI(o^kH1z~uzuog2UETijP9Vm&?@(Q{A5Cr0BNQ{bW!)P}N;mRr7Db{=oMQJyg#=jVMV6YQ)5%YyK8crB{H?v3JoH(n3rOb2Ua2KK>pS{LZlGdgt`bTE%6e#MGFMCXAB=s$W<eC~U@Wcos%yA<?#(TnKRz<q0!%DcklgNyxb96?z)d`pF9@%8@dm`AXEU`!AE6h%=0zqS6f03TMM`Hr7!7#HSTlXG`C`j$F(q~zKY?&0ehz^HN2%Nq+TKB6_P<3-qM&nb-uIQNzykjB>FZ=c|j<g&H40}aP~l$Z}7`7l1ftoYKgL}DbW4f~k-3}*W=vP*2I?ovz>2-lXr2yNxK4PTbMIogFOKN_87eqI+wQU}i^4Cb*wKr@0x;jx;P_f?cj4lhB->)pb&XiKvg*cw!Q+@(j5F7tDN&l+5kv}q(hEvrX%McET^Pbk%YRd7R7r62>p`}8zR#^_vHN-APF$UQ5*#9qvLaU2lASP(IfKDqZT3gX~Y9->Rh-wFJdP*#8|HTfPHutdQ#qsMH#{1^1-KIfXVEM3XwW>&E_CxaDhJY5=*B`U#`*ufs@yG!g~&k$|HD=#LcHoQVS!#tI5kRUyJPUD`+8y#@`Zx!V2K8lq{F`1uR=cONjYLtb*<ec>P6_ohpjVk&vo9$svocz9Gg7FB!c-{NTvDi^~M}Lm_2wo@vQJqIvz>2J%{fu}v`LQDC*(FZJ`MHQOxql=#lm)CnjE#FTMP-#pe!Y$euL*4Z53$!tbN')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_tuple_modulo(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
