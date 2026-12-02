
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import common_element as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%01|O=~1YbY{|%OoAx8f+%P<=*9ITbTX4nM}-81J}fGVMb_PM4>RsCI~Zp|T~<1J^dN|M67lXo@ZiCN-o1J-L0s@4gD1gLP-0ijbXC7Mud2T$lMtwMSH1V@&8zp_b;3)f()ERtO8Bo;4Tn)#4B~aPAO=Sa)o7J3idQ)-iJ>Nj<#1qroCp_BT;Owo&lPG*z6w+>P`N<mE8*ZPe1UabZXcIB$L04YZ+H2_@_$!vQ;G(NiFQU1B?YE9lFaxixwoz|D<heARj+nb1shcFbq@}Ptat6xzux|Sb$L(X1=agQesEV3@}a1LYWwi;pc^a>d3(?c|99Gh@UJC_Ifvag51bGB_xr?NvENmhK3_D4j$4aK3`eKVp#5PtaBd9m4Ne!@z3yl=oOX}+lah@a?Ln76CA91bF+Ik?Yy4UaW#QFfXN>WTnAO`YYDvi-t^~yt!H@@+JUxLM2}t4j6lk0|cd`=$5|kX8gr5X}NKJrj#H=7J>)F~tps=R|#wdYJI7=_~tW=<Dig8R>9a_zfK{)|Rmey4y#w96$P7cK@iVqnf1>r<QsMVZkln}M7h&hPhGlu;BQUo2zg-~VrYVrvt`17O80Q32Mk8%dHA(P9(Yas~{PYN5kl@Rh}HMk4q%d8*<Pb<Tza-%C9!4BbVjbP9lY1@2@zx($KFJIY9ZQ8}qk%<}QWL-tS#S*rZ7N!M6hq;=3m{t%?PMkR-)J-`gv(A}7%nS3}4CYmD9tBr+Hr6-1oyK;(vE{kjp4VW()y;6O-q>-ydZV%Fx?A2R3!M7;M#B%TG}h~Gv*~%;b$82cdhUiFTz#?GTyJ{yrnlXwZ#2D4ciVSU<g&GB-h5~&;h-Y)K7W01`?IIF_Il5~QCa=>qnmqrM&-Stp6LH}c6K)UFC63^{qMw+Qjz|*V)YU6^i%lMKM4mPs0i@sFjymZPOZjW{OLr|$L2>t&v--rinewNc4m=f!t6|_5NUd=tQ0{}7?r?+9hmQe1@yb66O#T@xE;w;lJm-mH=7cqn3(lWP|bIQ4LlIma9ce6BCO#DVJnr$IQVO&q#9HioFr#7IQ|kaxSVLoK}R+V5+e?P!to(G-}wZHIqhaTdU?X~=*I_<<>>953+pPhN4bqWU<8}OR1n&%>9OfLf?Z$_K?`-aM74d!d8kZ4CxHz)AZw<?tJ8Bi(O`~AGs-}NDj_uW9{m3GC+wd}h5~p-bf`W_1)v%ipcKIGot{A=lWr^SuME>EEL&+!%(Alpo9dSRhi*Q<_Va#<!edcL@(>p;nemOC<~4(AriEi5o)ySwoVLzu6uOE>=SdvdPl3jfF$0+`O;lv3(h8+W*->y!A9s>EIivk*G?8d(=KN_<4KRqxw)nhiQscs<-~xrJni}lIWENm!27IfO!CBt10TUTR_JlzP%5<rJ)nIo->M!9}O~SOU&M-t<JCivG!N@Q+L-{1D2xWKnRc5ftsKLfsy2vCl+n7;U;S#7sqPYY-O!wBu#k3#KE30un$C(TxCrynw)xVslbT6KT#BMP9JW!<#z}^zhLZe7{)5U<mg`bUaxuC!PFQ)^6*%|Fpi+08=?YC&@A~%N}-l%Q>FX;H<bdeSijm4Coyo?L;-_n#mrv4g|7Y~=V^!Inmnz4#mj`k~ZvqIaCDG3_4IBHpeQDTEKF0Hl8#1F`f0Z&&)>{uu_El{7g*3_>f=7=7xwG7ByEeQU4kAHJ;=c_;W_kxvB3&J8^D&1o{!$+U}l`dQqMp1m!z%ZROPR>mr=reGN4|?E6LV9?paMQth#u>ppHh~%D#U^(k(Yze2So-_ba5Hf$P2Np2_V+0$q_0jVSM#M1GCcNJW+kPg(ks-0AGNY#@Q+K_b;cxaiY#^z<2@iEQ6qhSJ~Sk<`DQc5g-gT>JeNX6cu@j53kQeL3GoEKFeP8B0VPmcXq1HQDtQwhlT(1?X^{uDPJ0ZNqdz{4oX29K3lx{ZV$PkHd35G_@BQ)R7uWeaKawpvb63uZ>8`j5op{U41O!R?%xCIBFO?&E(@)TbbKG=L(1i&gTbeBURA7Y#T{dv*{b%E?=Sgt-9}4L5@B')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_common_element(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
