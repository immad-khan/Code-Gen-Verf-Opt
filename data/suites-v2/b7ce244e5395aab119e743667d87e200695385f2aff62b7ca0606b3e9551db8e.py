
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import lateralsurface_cone as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${@tcTki^6u*<A9vC{vNfV?aiYN+*EWPT1%BX~{<dd#vRFEQqAPC6eApxWWjYP~Sh-GLB#6l4P3pPYX838AAf<^^tm+y44yOY^`f9$=P{mpy3zxR9Z?e&K<7z{(P{(1DzI|<PuO)pfJ%_+Oo^f2K3?-on6$cVNq>wQnWsy%|X6hw=hXe&VNOVs+dU*HzS`1Xkds<=q>X#vWSr~LPF32y}XzOx8W_q#-&A)q|Xg^9g~cOuC5oyCAM|Mr;zs^{)Oq4MB91c5uysD165W^z6kK?;`0v)%iZus}ca`p#C#L?cM&oWF~F3>^q!Z}Rps-=D|M!kQ|$?!>jg0;$A@`!#o$5^e;Ioq|ax->^-DK#-vQmG@R`x)6vUh8FF?ho_cffvk07<=i>gjZS;zdRXW(0d>iDNaKYRn~pdq&Ht$2f*^`zs<#}(B>*yBr^I?zS8X61H{dbjM3IUtpniCD<I0xX90I$_rR>||LOnn=t-D)psFRH#%g%-*|0**dPzP*|Ud*nijm&+FwNefC2;!JD$uWAM2v9yxRwVG{vVsU_f$ollrsWmedk_LacRKZj95C+wzk%pXGs1cus-q$a34mAoGdS{Sa3)DokX=EBp~jh@3<Q~J5Nat^$YIA7BupsQSZzj-CY9O3D$a~8a(C4~;LCuP4<S(gP;n|>NFT~Z-OqW<GK1g+rqMlp_rSr^W(0XlpP8>Mr(ggmp}V9-xql>qIvCNcpviRfr(l8?`IP#s<?NM!x-6$W?6raW-)c0(AifuMKY^vk3GBKxoSv9XquuTJWctTsI#x%$7nrAvyo9z?drVH1W2h*N4`)YBI|1q|QuM+#5`p7gLdULkCBrSQ*uM(}WGs`+=Tebl=ntyw;p!p3ZuuYr;jow^9G*IQEy_m_{ga&1hDN-fwB+P|wE#Q>f#m`TIbP%Hq`o7R(6}H~PT6g$+nD<aT7}8sJg*Hj_uft@id8F=AGVg!^*&=A8d)ysMz|3qJX@yre8R0`1TU~a`$LA=y15<%>R|plI*N|@4g?Z1t5#>8&OAgb(nPwT%|1PV5a<S@e9=1hg@9_f-(1-0>WLta7iyX(yC`61aWP5B(T&84Vsj5ayjknBEt39WgNCLwZ*4-LC;S&mvp>>-mN{g}>3L&;Dt{}wX`F5Xkg+>TD*U1i*0^A5Acxn*;~zJ3^AP0ahAr_|Rq^Ue47w$e6=O!oG&K75J58$MV&HL7*0d@cV`oX7SXD~tV|Bxut{gx9aw+D;=+%zf39?vM8u8!e`ba?sAR{QSh$nD}BS2=gJ*0i6i~u!{b>y<;ha>{K<53QKDo1IE<klI@b1aNHxC3df5&o{vjZQ%j@fLoMdhJJBB!<F`c5iJQGzr3l?vyXLn7U8rAPAf(&`=nPI}_)ZLeLA8ltgPzLEi%(f)|LbtQebDr=LKWsCJ;U=Z;_nT~O8mtb1xa0(Gz&BW$mnzgLB|KiKo3vAybU+8VwOK~hlO)|CMt6yIbLAh3%Vmg!&bT#tzX-j&t-WTQ$Li=Gb;pO;0~IuqE13YB#oyP%tyjuq?;sYJVCd4P<9YLo8w659!xhQ>#yuj~cd*m38yt=#gM^hGKPnP*k5P10o<YZVomXoDcz`qi7_8dqcT4q=<KB}<A3@`lIF0VSK8|B4~>UC3^-^xWD>b!-;euo@|gPf8edVdG6B=|28wJQ%_85aH)Ny*D2{R?&ciYG~&VdyJ{?C0rKv=EaxZs?PMg6NrZ$A=A8CP*{f%4|m{Y)rR{zE-6|O<}uW4jh_58Gun-y`~@q@dUfv5z5m3n+MEgHtpw%6^u<SMj%H3{GZ7vE8o}q5@RN2M6OMaGyn~kl#OP6y_QJrI!ZKVVD0!`~zZe^MgSSQwvWE5$N(??tWn}vs%v>>Epn@Q~@*&+Z&wVgn;G-B0yiHsuSC%mbfujm$qSeduQNcS*O3$8Z01Yu!Ks_ispix~)H(u`ix|17AxC96+)JEqJPU2h;L2a{7GV<4p%K)l$T(~ZJ!jF)ESjJRXrrHv^_rG5hWUwrWpqI~a#lvj^nxM#*N2>=@vB$jM!jWq(x%eAf?@L62cnvnHRz22epIoT{(Cr7JI`0<<!wJs`Xef1=B)BPI^O-xC2bMBbu|GLrBDuXNco(4pp6NTbd|?adLS28L?TxK9CaDqE=+H~1s8f!#HrUH)q|h&pe*h|)4Ws')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_lateralsurface_cone(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
