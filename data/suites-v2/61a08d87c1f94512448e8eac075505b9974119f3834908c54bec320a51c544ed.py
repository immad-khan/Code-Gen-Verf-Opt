
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import min_val as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0o@J8#=C5SI1uD{<YlF3@D?+%6d!6bLeP%2c4)Gh_-{qksb_L4f$DHorjsq9PTMJn_goO0)yCgKEXR<Gpx~kAD7>B*~ZTc~t**J+2?y@zvAA@4HQv)h|^l9=UiF;=9S?ZF#@G+mzzV%a$xR$(CaAN<5D1M>#PU0{)-G*Hf|Zvv_<3{HIQ`xgZn5{7U4%{JZ*~$qSQwW{|5T+jM=uEzVBQPrp@SmDH#d>Xv!CLwV%VQofW+w<uEY>$Fv|oLROgLfC1|NWP}A8kQ-+GBwHPCOPoAVKHeK+F}!vmsT-I9>9ZRAs{@o_F?l4*M&3N)R2Yz6EOVWk&dvKPR)CYPstl60C}fjurDBuPql+&P!P*kJCY-W&q5IURDgO+du}T=2;UnVJlo<sQn|ANF~j^dMcL00Qqc-d%7LwTLF^J@0Y0+`whB(<dJ*6ujm{EUeds}=yc$l5X2_mw(6a1LW?jGd3bg#oNn+&3$c@c5y?TnkGEX=~Cagx}$^br|1$$Mqy$W8i7gF&uoM&j$VK$}0*t9L}oYF*$eB&iDu@6>Z-pR<5@fe!#Q%l5FscB=;TSv5yO&xeqZ)PHX))s=S1M_#kof`g`5*|8IKRn&Zfab%_+A>490#;`ZY5^UZJL<9)4@8><;%z{3HJ1<Wqx$u5G;im0MUqNks`tQmjezG$z}AZH;}9CB)khGS<%P*{(NYfW_U$ZTawQl#^2{NNL(Yt?RzWM3@s1~~Ox^axSB+q|8!OEK7sj_zW_d&H{8|ImG>)&j)tcoxFc9bcj))r!<Ig0B8KIHJ%05R>>wxZwBzFhkp!8v9fF%~&%^n8pT(JoaaCIuwjv218Pk%Gf@oIq1_naDlk@PG;Be?I#wWWU`k>6Htkx&F=k<P0(R*^9w96qexsBN?=^6@k2rtc_o8G=o=e3w^GAU)Ad-!3t($;)de{4Jboe`%SQt^rn3Sc?(SP|%wM4Kg#}h!HBYIPb5HUbJz>?`#+C!ok@brgQ-L4Jv%D3DQPk`&@rGPzuMT*u#(=Amc+TG`dFv20jaDV3X_$l8~#?4L#)!tOZENtpE`E1c)>i>w-o(?M@o)_~jM2QlI>4=3&l(hKDy6-af<M00$3;GRRkkMlCk9`Cs6A<m!Qk#qc`F9bU?Sff7Rxx2yV(022}m5KQsJ*jTN_+j0!~F}r_uDLP6V@#m{YCPrC**aV@CqDiE?M-$8ltE;{NDd+-?Z2vt+-YKyj7RjG8MC%km>{ULFNL#4O0lO$RLi3kn6(o#$ZxgU00^<m80!Grt^s&?A5Qx+bUtAkLahKH4TOcsPQ>TPZ4d!u*Gpu3xrCZ&wB_ZHpr>rl|PFrV+oX-an2^`VB%VUlwh(Z9%ma6{<a#Zoy>%IsDrmaIc<kCY+)NyDy{(x{ntCa;S#rlC4{reOEVoBL<Ak#o?AvNMa{xmYHKdkR#%_IGxQrHBbF(WYrEid!#h5C7e#?y57eB<^)Xj_D0i}Dmp+UkSt%FBP4!|*}')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_min_val(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
