
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import reverse_Array_Upto_K as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}q~M~H1j5Qfj(lkUtsFo22y)5@oyf@!CsGDcJk=u_~$>&%r=A39#$%*wDaElf)j223jxW-)9`8xy7h<LZKGVStNi{yyIBQ+293%;Ui~Z_cUeuG3vzRb8`od6s3H^R?dkkBh5yjAsD+I?jOtC;_}3l~XzMzY*S!AUA@>$h@f6u`nI7u%h<exSlFCZ{29-#cW&MOpGVv{`6fVRZV9%BF&3Uz&sIIXn$JscwR8sTG`0;tjK(KLh@;oa<H<peK@Hu9bC2kZ&EET4@aZbNwGAzZrIpo#@+?k8Q2NfHPN)n%Bl7d)AF`yU6YLJ9>DIvZfRdt+OOIN*c;dj*pu&^HjXf!*~J5Z{ek^}eSrhpgVy1t%I#Lx!L2keh{XZ#aE{EzEjj}+E7@L_<X2`O^^AEc;CEUkyb-5$$Mzs#GjK3)NTO+xa$ct`mxk194+jnd4(*uZcZ|ZyF?UeRX*+Oj%z@|XC&Fy$(ZEr_k-!naF^Pueblqx2&JNkv+)X_heZ}!44SM$cJ8qxF3a2bfq+H~24vWP2Wp4fQIN(^|_>gYvm>Ja*fD?g}_<Bz&sICm-{BSDW3V){prvN7d3&3f>>A)EwQ~&?jI)7&aX8~tsT3BIGo(y6Z|2*Ja;2hw5ZKTfU@&t4dum!jfxS(?^BK*}Jl_ZVuG`-|$1dXT#=5hNHU@Nc<7^H5LTi?roA+Q82wnv&JpD~`J#;cKms*RR|YScl!&Sgg24qORbk%>t;DZ6)TE2*$?j;iE^5pWH#0$dGTE1M_P40%SPRoxW{hiT?rDZ*OTml8~*9Cah<!%J<3(yB=*Oj8q5jkArFg(a0^-k@aQ*iciXY9w!MZiSs(aBGv#Wi!nzohIQptF?SVl`1Q26L<J-*0-(@J40U^yzFWuRMYO7djoJia3gS2$0sXlWGxu!<d|bBaUkNVR0z%ztOaA8g%()R&SKS~Zj(*z)4JXo^;>~kfSZBafZIC@q@JddJc|`hxgHg9a>+~JlFr@0UBI2d9l$-FCGg+mB86#2V?OP_1ygs9Eacsev%}l9NQ(SYZjl--HIa*~{v=OI(GaF7G))$l``u^Z9FS1jxShEdxDU7=cmQ}X<3X}ogxad_esAn~1b7&D2zXR8FK{Dw<~;^H4m<%o2|ShUP%JB~+A>|+xLC$KfT>GIFGVBl?M~C>6naI`O5fO=Qd?o^aMKbtZg)2=HvS`5*UtgZ0?z<X1JCm%-`HK6-l@$-ybQbqya>DiyaK!myav3k`hTdU`Zn+u@FwsEUm>aXZ-p+YuP86Ie%T0%Xssug-<em;S_Au5#GN~--01ujK)tjMhUPgx_wNAj0`CFu10V2hk@~@{&9DWM@P`d|CQG`~YLV3^GelNe{+pDYU;pDkT$E?N-#l%t=7+#Xz{kKRz^AH{%R%0)>zBY6z~{hc8ILjS8~kNiSU9E4SX()7?4o|a3UR;DDH_Cb>+1<A+Km1+@D1=S@E!0y@Po(Iq(YEgLVAKmH(@M$hh&=>7N!SS3Sh39s64jKrEDC1u|ZwBEH3`2zUcb6EOGksK9iT0+w~#b0g@K7+k#+SzNA*c9NCBD_MZt`$i_`*36_&)1AYd60)7O30e+QNt4FO+!%bK?Wh>Yn+`knhGx&NB<q~TN{|5XH`~m!#?N9;iI&g*6kXlVj0UW#LuJh9qgmZatTWZ8~e(WMQYEq3Vw10$sU{%RiGpjZ#x5Cjsz~8`Mz`q&KBWzKYz22Cjp=Cg|SYh!!^mp@^#)PXT@)-;Slt2a4Gh%_-6J}@4dM2mbSky}pYchIoLPCebdlOo7wV~81`491xQ7Z')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_reverse_Array_Upto_K(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
