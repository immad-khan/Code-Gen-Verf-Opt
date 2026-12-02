
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_lists as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1EA&2Jnv6t`z)XOk_IQs@CBL~b-dKlmsK;!=@zn?ssbG$blZp)^2)Kt!4zss@RFfE!Zz1GoTxLQdq$i4&Ks5EsO14;(o#Tv*R^p2wc&S$oFgPO4lS&)9w+_Var`KhI`(hY&LF4=MZO4TH&_F{_U~R`{%7@6v`2D?(OuSuryyBG%B)2>3%bEb_C4^pOpVLU>Gu&1MZSmJZpwanf*v6+P%TlMzTs1;E445%`IWi6{$u<b}x1OJo_ah5^lLxp%xq3R-$YV4gG#K+CiiW<(RgQ>AC2wFk8$P&=ND821ov6olkOA}*~VA1uYdM80S)(`XE><Hw-(IMj|p?FpzIgW8i&I}Wv{U=E%}G)mUPWZEmLmGXFj6(?CS51n6x+DkC(WyRbN#BGpv?f`j7QkqGcO2EaXAg*eW)r^8NMi`GFG9~iv_A^;{q5DqWewa~X=B;X#MdKEM7>H!@(j0L0xmhIYr;lI^xf!1?T0~+D>EkI@oGvI$HIx=y+5?B&uv(Z4Z|7EXA)35oFjr~klY$AL;(A46NNcB|b_Q6UEv&ikVq@FpA<kNG5LH0^Ur35B*U!f0Y)ENMv!)|l@Ic*q!>i>XJZhR5b>a`C%~>~Y>BInRGZCRc-vz~Y>ToPrww79zr1x|7Y~t!4ejum{2PK>n0A(+uoD0J6m~=7fEN<e!;tJ|4awszQrjD4xvNi!LR7AB>yq2!M1j{%o;C{CWXyA;IXieQX+}ggfz8S^6rMK5tu3p;iUs#R(Yj-cl-aGHb!M)F~zPnHF#s1Q@o#+H9BG$x^J0S7&kYqk0-OR?r+Ag285F@fV`u?+p-+%6p*%FU_`{VCV*S_4?8#0<Zxz*Vx;|(@)ZFKbR@?RG=F7B<#p^Fe}+aCkTWpUFxuwg*PN`%<(R<#|Kv;cf|btl5lCL%X4(`TdNFw}iEd?Jy;V{;f6JaN;<5|NRN;Mxm`Dp;qnXh!7GV+0UIb0mTR2kp!@>F6OD%|Z3bjR=mOyKGNR+x9~JJ#BFTq*DbUwg8I`rm=mbA*2;ZK}uoi&W1)(m?})F>UQ=JL#mS*wkMw)FzUL0Ih@$W41Q6C=8#r7H*{N(tdJiy_5yT9V_8MDpk|2*kHpwT9tPgIftcJF%D_4q!EeeLy}r)rw!F3V1k>raP4#d#tx|RSjRJ=z4PV{~YK4$}iM}Oe>6++18~Yt8%h=?DH7T%qaOG_og0%qJR|BMS-rWVxu84EmCY8-piPJ!8hlh+KFmP7`9`Uh5rL{}kYTk=h`C5wS_0AYrjx$E0i5Bvmz9wJY&gNT4aNHg3E8B9st4Sr1Sw5?&4A?!u?Lri+6cc$wRUVoSRMM@31py~Vz9v|@)kC)Q<}!5B2EiVkgPI_R`1p+bHD?^7hc0bhM$Hh#oUxd482$Lnv!7hvo7)?G-TU+UiQVV-zy*y~c7J&5-`$P#;w5%R?IdTWOQ`{YjHr}Dpo##=L;`Ww1u092Qn`4gY$$C--J?DH#SfZF&sg5-OcrsTDH`gr7--u8(xTERrl@oLY3kCT8+W(1uSDgau0-EVx*{L1%xHY}!p9~JB7xb})&766_sZg!Nw!blynXYli@*N!%X8;r|J35Ed9X9-b#9;bV{h^G9skxB%aabTolDkuQd@YVzfTwXXXD<TrRD3FR@T>UZ*dfLKbvj-N|2%<XvEi?LnA+1kK{33E$m%Q%oOskcKTK08nSn_Y1u(nX6zixuf|-nL~zgCt1D~D0}c225|FEXpYGs7UIb&EX22MXRVE8GQc98XT{V1Vhm^SHp>=eGP<dn!n6L-!f3OeR)X9%S__da+y!8~obC^h1<0*z{BGwwc&x#w90zggl0hKa1AF@6-S@98TV!$T4MKh<rN!dlx$E*~fO@e3?V8+XtOGi)f<~rwoYNI*gU`sDuZn;fsqURq8jPO90Xk_t_rUXlYiltjIn$R3guUS6*rVVpYAis7&V|vY~lg||zeZX%r;!)utPF=_|H-|gQDoYvGxc~*U+As&A+58Uy&_%x64zh-d0SFCB*sp{ux=pB+A1l=V{lNGWvhvoPGRBmfldAsjfPElkbPX+}Upst_auy*z>U7cVH@%DUh|N2%^{2mZJ}yzuF;nzRZ9A2YxdQC*;b+mY&!;RxKRb{P`wGOKkm&Ai<ry7I`q>uEh<y75asgNbZ)^YJl4d55t2M?$RHoj)v8pjv#%q}008%cHmK`4Q9XA%)`C~cgEgh?~jQmPO(@M~HR;V;6pGY*dtN#I^_n9F')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_lists(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
