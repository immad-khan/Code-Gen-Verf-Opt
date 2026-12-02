
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import div_list as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~EvyKWRQaFcrlax1t~E)oUJb#y$^ClmxJ4IKr1KolgTXe)jJ3BG{;pd~F5bQDO}&~8VC$OFRKKHF>Wj6Gv7r^vBq#$$Wl_O4zPMR9Mi+HC&495hWm6wOF9V*}d|jUcH98g^XB-|d5SXQ(^H!J+0Snrb4Nu^9@^mBFs(Z0X5A_MOS~3(>qW!-t|dG?Tx65x=Yb<JHI4&EKUrSum__nU$xaDZQ0j9cS{%uj}jU`lgvI#qhU*Ig`)Uot?8oM~0UT;mL2oVX9$L1oc$|lM-pmaCl}!XQb-N(A_$GlArsg<7`Gz&&(7I)@2joR|5P>HotLqu4?QFi6nv5C>t4R4OKf$BUM)|bdP{dTUCl~w^*B3OPl~KK|RwDjKa@Ye#`dUVNAD>(9X4UP)Ra%E4MAefQ&uiSaA2-<L2+ZE7JNAAkt-;NZq;Wj2Mi}&oY>XU=)7C?%5QBAcCcjp_y+2kWxhu!CC?`EYWLuEs>-T+cQUkhJnc&T8~~YBvMFg7=j<GtWhmPFdjcIl>jg@zZt*}fbkqb1Y;SId`AEf86vG803yB5-m;v#=`si+SX(y59O^a7bvSfsE(W_xy{&uIUO{yiC;|ZpenBBPDFg8;mN+&|1Xj_|!7v0rqDfA3WEhKRi*65DW~3Wv7~A8XZlGac@>T)cfTtzp^K9ZwV@J+9clF^8V-aZ2X;2tBq8a0ERU-h5dN^AaLc^G`&AUBh+Y^^L1|#cap&MuziyT0HQId;eb0deBe1Zu6662zKfeIoLPqB2GFoK`7Cr0**5RA3u`e}iL?4vG%pNrh>soXrFVRHi$Hl(CaD6SH)85P7IVR<rQJku~_f1W*gP8!6f?Qd+jN$0;1`r0+jmkg53q=TkCsCHr#|CbyoAM{$cFexLOBk#!H=TGa&tp`18Z0=2>rRpFy!+Rvl5i*R$6tBE2qlm=)mB=tQ*)-5F78-z?r@9}<v1$4+C2nh@7>vwssRdRAVdNMOXjTph*fgoQ)reo^#j$CtP7F6d$1QDh==usZf}sjEG7`^1FltItnb_?il%sBsmb@Sj!mt@RL)IA=<~2ZEF2HABHgWGc!(LnL)3L3_>}6dla{I&J?ep*NG#lt4`G$L<qwa~UN2+6`&FD)Ih}qaIXExBP$%5FlRfn$3t>A+QzN%%gu(ulwM)ujV+d~dF(hI0FjG_pBunfM$$svobS0D4TKL+C^Y5M|#!N?ZBi8KUkx}VigilS3eT0c7tVKb6y@ZzA-Hixd)$TM)4vsd^yHY4&t?|4B(wsX44O;u<dx?U@pb7v(KMpdGkYfIcyeHsEb!>loPQHWD6U9V<6H;XLHN+k`OwyJ$0a6bvQN^>GfAJJbf<vl(FFjkcCzH<3xEr!i7u=wi+i>@yNgG!{MD1vWIrOVFy;z}gRJgd!1@}5h`Uvav=^dN6D@vot+s}GTQ)$7&gAEU+OZ2')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_div_list(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
