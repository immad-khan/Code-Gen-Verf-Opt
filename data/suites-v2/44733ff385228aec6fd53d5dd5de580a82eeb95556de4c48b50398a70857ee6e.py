
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import even_odd_count as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|%xU2IfU5XWz~;JVgADI2A=7HmbRB?d)8q6jTbutcqbmbQq3)UOjN*wsf2z9@wX_?7SmM2QM0E%XBmiWE>tcriX0BOyL1oR(5Rp@^yLJ?FZ;=kD3xO&@x*yR&m<=KufCoY|hq%5t2t>@)7ukx}<i7Lks6tv*=zzd;;GCX;26#2ELrevBB_<!X<JGDJ;7WA#{N$X14!X(;Wvp^l2B8|1%6jBL~6Y>hTV(>?UJGI~_Rv>|4t`+*n3&Z@HRSJxoNT6J`Z@u{O^;Hdrwc3pQ3apjR8z-rj9BXHEQ{wya`<)WzVtwJ|=%&Ma&XK*Clh-pYn@4ez03M`NP!%*NIUW}V9Nbb~zM6qRf!;4`X4tZIr&*V*}p`9v!oziWl7=If?1q_uQwNWcZg=R2OVtKrugsggrj}EG%bJ$m6AVwdFp^f;M@1>h>#aK&_tRWER6C@u}<y)x@3OzB{F*?0Ah+7_8D8{!mGP()GuYFx<8ht+e9@H85twveBMj*~3l}L}lm=$~;&5|LK=y?)D7wPIC_4y;Dl42lA<~TatY|G<KlFwus03Q*xH)v8Hqymq7troQy{L}z3;BgJ)BX4#5p&v;1s23w{9krR%egX!7%q0+iO#0dlz&@2cc2I$zP=D+q!*()Ug%~mk5|wuohznqr$Z_Ox7`j%DCrFw|iRYjPWeEkpL@FtT;PMta>KmX|6i|P3)4V!NM6IT=G>PW!Ws=YBo`<z~$-AI(+?M1&G|1-Cu<W9FbsExbatA}QWy!$Qnyl0~GyR&>>7PdzO<Vt{?noW6INg6~-i#@WM$G19ZBiZZT<L=|D(mhqoVzfY+d8McsUxd)=IMyL^Gs1iPB7E#zxV2?OcT0ECEj=2%7U1aN;5FPTPJpp%jl;d++Xy|s-LRzV!8s&WWw})rQGKwaOjdDjafXM7Y)i6J}AYO&ibGX@oKqGwK;Azj2lxl#4VIn8SQ2nssde$f4Nc2r@b<)ds1_=9JooWQ{3d4=hP1QeHcxL<1-(Qh$X&5)OJ18L@xtQVsTh8&yvt4t6~D6T!fS~5u30d#51G`6@M9lxj}us#XRSN$5wuNfx5CxJ+CEjAY1~2VNG6_YSR34xoQG;hY`5RYcDHXUG?)}5=v|{&)G{tIOoA(T`)THdK@p}CDO@t+JwF*$qkU<2;Dz_P{$3B;RmXJkUW->-c=_3seu@`CQv)=L-#rU9uW|*LV5#EAaR0FXoH&c8JQ^1O6~}s$s1vwi@ylLi_lP7q75X`9qQ{l(_wg*`@azcCnq{^yXR9wt4}WAm8SEqAN4@dJ-jFEPC8D=T_FN@I+-^zom$<fAr-62eaQvZ{6A?uj)O?WDJtT37$D+B2(F7*F=~AEn~eNMLFVETC{lb!fR7=ms5g5<2DEGds>D%h+kIr{rOmy9NO^&JVi^fYHCZdp8rcX~%StM9B}q)sa`zRHVE&{Dlz9vg(~UfUqgc*{YQ&dB!Beng$OS~fim<)%9iHlYAcchaV?K~V6;W`OmJiivwWFUFb+BfN`mn2TkgvkaaJR}~`gwJdN>MjgbJ3c$b7oC=xN3ydpVO1sGHX&pT$!saqJE<-BWE@Ub@{c-Vi4|0>r+cnfOGY~@{`T=tB<VucyTOqma35OuL$?=?bNJ^rB^8V-csiCDYKQFc+b1pORP@aOgpB^war`?^xal%s&yNPQr3{+31~|BIC$tzs^uM8Ww|eOsgaM-Ab1j#EguR?rU8=?Er6w*Mk#C!L%%chXNSCpK%VKqxay}nX1e>>ZF>9%g7)6s')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_even_odd_count(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
