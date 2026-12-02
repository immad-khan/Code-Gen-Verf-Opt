
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import return_sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~dhONbmr819+fBpWrvUCCi{5Wxi>>@?M{s&024J+ndb5VM9LL3UPl#$@PKgl&RL)?^c15z(W1@gQCzn1kZMLoV(Z5)pF}aSglb$;&{HJ%pe`+_4@rQ{7e7GqVu9R9AQXRrUYh|ERBeb3xOzr-n9D`0?gOYQFIb?rfwgjUVW<8cgC55S&VD+Or+85Wi@RaomK%q&G%-yGbvD8_+nVNx~Cd;U~Jn1{FRZ6$TAWnj83~{cLVfAU!fSDB>On>fdKXVeQ9HrkJqyk+VdFUmGHe&V6<|tpV207LV<UOzbBfK6rAtw^AUu_|BursxXnlLszDRO<NzfH>Cz`$b0+t)4lf23xKS}02z;4!vu+)J?x6$M|y(;QWOBWBm?3L+P;+_qVP4fg~El6e5tyma2}v-|MjQ|tui-frSd!O3lj^87=J4V9T)CK5!YIR@6sEGW%&3KCE0LkiE9)0Vk#@MBkqCSU7vRSEF#7&7#AYt$@STxow+JcRoEWMsR9hpR@itDyH^#iiuhCIgJ!x?k<)7Irne_Kf<>1r>WnHrC?b=5T7vZv(8f6;h4n*X@D>w8)_-hG_CHsIfq!03uN2)XC4-+Aw8_V6)d2oxN#BZE+#JgwTZa%>mV+$E_8_z)o@kERKnD<ydls~jWf(@|VLaFzvvkL_0sdwH(?+J_S&cFs$XHPKfCn5GxE}H>+iDzS1FowB%R{zfc&_IF*A4fPfl*sGUCS{H*L9F<BLry;X^wh8H<67zENhTaGq~GowVGol(hbML>l-ezkb@u$_tS-tqnmhN+cG>X;5u$_l}^Y&M|Vw#fQeUuhU-|tmw14=$yF7~{*lv6SF3FwW{*7=nGfSR5h7BHUD9}@d4@Doq{)&dM;Zb{nD5FJ$R5Ph&?m3Nwy;RP5o^K{>2dXs&|MPiL;F;V#VyZdW&V~_ajQCc!$aM0rC(FRk*z{f*s(cOt<FmtT<}-qg?Q#uXvRA(0l|_~L+L8pkz8c`xJ?vnK-*|KK;7|7!?Fz9gbswrtzACw(^l!qi8^&r?eFQ^bGI@%AIB#SbQ*;o&Kn$xX6={kg)h$ibG+VsBx74TbUd5@20{+RVQtsGTG;dM^aCgBcoRH|lf$tMoH)=1rdvC`x$o0E2VSg$+L7huvs-hEb;15pLgiy#U`V9)=9C3zoY$3tx@Z8}?s&^+komDR7~o{*!4NH*qVtav(0^;(9hyB`5?m0@khc!#;S1!g19EtRym3^~#QTfuyI!vg@UTOm7_&WYu@s$oAwLF%>S#v}1k(~!eGW)kccOWdo}Xv&OFzyCM<wU2$_#HU#!KFCJZ03Awx{CR4ZFJSq{1<+2CZ<xIr+d%BGwFP=1*;Jk3(Hq%E}#mnXv~|rHn37?xYgikFs4Q|GGc;C{Z~qqmrh{ot8;MP9P0AIsbce(nL1FLit*ZcKr`Qu{`Q}x`#{;T84=!12iC&0D+khED@Snoo^SbI9pUyO6FcByz>0j2xeR)Lf6vrwWb@CgE7Ob;Ha#86IInDI)%YI8IR#_6uU&T{Akxe`ZcF2YyFdrF`_nS{rOi><>YHe{E9Zy31Su+#Q7kwdWCZ;i31Dtos*Qn?^R8>rYx|(lkXE*M)%}{lF#KNk#ElIy(eEZRMUK6+P@>xkuG35$pQPiSLSlsM15KABq#`0<!St)S4jE|5XX6W7&Ey_n@e1bCCm=b?9LddP2c?UgU4sjh)k$I+N?_Fs4kvNOB6vV{{Rqfv0cU(zRFQK9t#D9o!4)Ce*MnKOdmV9{<yVTsGJeGi7%_!4vMvee`;lwC4GJjBqnx*Vf**(hNCL=4WRY9;h?Z5TTv7I2v~WU+_i5-J51#8J(?|l$w!CkGQ}xdwDcEOUY6Od`hwA$&(2-`c;)T21tDe{qe6tv$i~P2XDZcZsdJmsarPtZKb!*8Bm')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_return_sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
