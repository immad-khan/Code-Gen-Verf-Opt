
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import remove_elements as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~c&%Z}Vc(7PUwXR-;AB8EUD!~yn@L!`hV0tulNk3|B+Lj)3-(*#D7L1A{(yn+K9c^(k21CI;$<Ny~=f!z23PV5Inb4MVJgqEr9b(O2#ZFjf5BvOs-db+y09_`(IJBp%{@$UNSXLx7@7Ha_Db`b;U07w9I0i*zW0QvxcV+bSyhy~CIAQ6Ba0*3%mLXyZ^;1$3oHdbJ}s9KT6NS`26ikyAMu2dT|DAfj=+EcyG74~dWYE^F_u8+D>6rP~8IM-0)aFW+UDd?xBs!eaLNl7idt-Q5$t*u7HMb!}l{4r{x735Tbfr3`(@jzJH9%-t&asw{vt!w4g2cYXPfFl5I0dO>2DB5&{vzug?1ZgG`Z#TydQ|`8eODS7|ZqAa?e12)Hb_tp`<f5)DJG0U2<E-<<&c)g3NhJT>wnZz!q!6396L2~gs?wD5*iINubCY2&;9mQ4Z8YS3%nr_Ki=`|cU3f)$T3+oNe{3s@FTa~vvl)s7f~E4wvU_1PTm6?dW!)VynoY)8G7+Qsm@0w^oAu|@*;opZgo|6zXLkd*r>K!u&9;bzM3{08jRXTv-SYZj)PX{qCQOQIECgW*8(M;!mtXz;^Xpg7ZPmmQ(2A4#@)`5C6;Y1IZk0~uyE2n(VxpYh5UQrk=zwK{K=(49PUlM%XZt@c7E8ow0QUm8udOBTb8n_x)IpVJiuUk8v(_sqXy8b~)~ADRNsx+mr**TMI9e1{jzv=m?$=|PAkR8vE+`nEK4r+G9<@`pDS*0+#JhIWRzFn^sv0bFzJJZ2cp_61+q3Fo;;r1VW&?ZHlNoJw8&tiaAS`9Lxa34xJ|2o(asqn9g@i3tU^g4c##93VmQsrLZRy9Gxoc$<FYW^H$KKwaBw5^#VR#&FpIm{nPoI@H^o}a;K8#k8aPdf#Z;wX-JccyeOt5%d7u@m`LK|_A1ASa4dF4^0l_b|A{z<+X7}$OpkN3m1>5ryNbcXR6iyEy{LSRQQcH3cy+|PxRgK82cvT;iq<C~@iQCg?KngohH%EYE;%-)Skdnq?MoO$#OqDV?rdxNuyU$bECMcNU?{A7ALZCy3*_;WCY6u~j4vLYCJ4{@~m)<on*%+vts@{r0Gvdfnpe?NaP=FPvy3?Q#w0PrG!a{$f*cnQGEk#h*!qE~g}Z8YcgX9(3Kd>gFg1P)`e*7t?-mR8iB@NlL#wLI32oHbVd{UB~^t@jhvh-x2L*}_}Kz(AzrtqrJJG};1@N28XMwOh8-P3&#L%Z#9Pp!T#^iST^~YyE1%%ZxaXW3d<wJD%I=b2cUq2aD$~M^`_TsJ)W0d<L6cTm&!$@LHtJGIS7DEfE>SrARNZjx|VG<<G$u4J>j#JvAVlPgKPwF4GQxc@$7UyQ`lGEn3Q=v8Id)0B-<z6Tn*l;Pa+<Cko95)n{DRPS7TxvVC^gje%?|9^`2G6o6~1(Q@$&P+b9V0sxGLi&Ht1^1sBs2jKlOvG^d^xl}@%lm-;Q($wVHzn**W?|&b-F*$So$Ia{iJimn(wRq+(Ybv6I_W#!HdV^TH5?aT^UXG5T{ZF8p@G>Ksd=BQ}qIRY4dG|r|_S9m22;d_C9|QOVz^4E{i}c>w&;%4tA+6Y`B*=Q4x1L`)p50MDuW29DW0_g0jdYz|In$Nixw-||uX`ngOH&|kzX0$hfUf|24d5F+h^)R)JI{fHy%wI3=;s{TGse_026IB!&Lveo`xd}=0KNzCgRW{woOqyM{3c?ht3({2_>!w@l02PUVOnalyETXpOOV(mhq5upwD(1+sSvYS#x&td!bEzVZBwfq$i`F?&b6WQ=P19c&qPspSARC9y1G8$iHodHjzy}vDJEy!&OH*y#@>du?gnEw?rx2w32(`WLI_%)m6$T92l+6!-`3ckGiLBhRwy!zK^B>M3MLQ$&ef&?`wm<Vt;dqss{pP=_Bo_$SYg-W5-;9ztWyfo{z{=5Tk^N_2#;0BWn3>jRIdC9z|Z>HP@k>eGCL1*&uPuM!+hOX05d0Wut>_Pr}!1td%CbCyd^f|uBXetMD_sJ;*(s%vzO{gn(&t5QjL}a3=NuKt%yLjHr946$JTtds+$*Uz8rM&+pIHMttqW=AtgF~Mp!FGh<3+3qNX4@p|<>|lImbjTKX%1-vHc*^b&;cGlhdC<1=P3bz_yYp4@wW#7qqpkrT+yfeT5=)y9?Eti|q1LH_~720Xg')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_remove_elements(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
