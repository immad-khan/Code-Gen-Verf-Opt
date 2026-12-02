
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import common_in_nested_lists as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0oE%We}vY?Iw=+9ri61VL5OI|u#&sX!42PDBFbhCpxu!BPn|f5X3U<^$R<*dIU~>1?z%vorR3UQNYi2y2h+89&DMOfSD?S@tl$99;dg%GEHs8tSPUW@@;nhC?+x0_gZ^sD^4#GwS<lc%YyPP%Bb(gSXS-)wk7f(9T%F+y?s0;J+b0QA44I=35EShRsAr*;P=5Qtbg?3TzsbTfiEo0c%BfrM}dSyv@3bmfB|0yq(#|S(or_N}yDCK?ns{4ccG&f-`dfgaX#wtV(I5x}$R%5rBsK25JE`d$@sG0JbHWGS$1VzA;QknJgr$Lx3Iz%%z|fL)wG&PXHeY&0vL~s=8759=GK-*42@ryAjxdPH6M3qo>@m*1V-#HJ&qUzt#I{P}W@S+byOrxo%9bpsc8%45*-N$F$}m#e%iPb@a-+gRa+&f_R%SH!>YBey%A=Mhu~fCj-Qte&|qxnz7VFk{K(BCp0%%TGSj8k;u6PHLcM8izpx%SieQrQa^}heIb5Oa*}M$R|j!Qp>gf&BJu#Iz(<lYBO)p6tkt3<Eb;^_2Sl|{!*MGjWjiU3VBrBR)#9~<2vQa<b_m=MmlAjqsV^&)P_N4`@4r1+R_o&9^A{)U@!8Xt)$8hPUA}vE{`T|f#bCW2Ezdu_dv!55UGFU4et&xM=F@vBl8pM7z$cg`0YICQpm-&sA?J+eiRX15V$|4b6zGi%C14>NQbh7#BMJBiD$+FL9xdn#d}LfuOAju4NXot0LK(_o46;w6;3ZwHASXfhhZ<d+mdnC&vih!zr*S2N$vo4nUC&J<Q1?tIgqxWx4fIK5Nku{Z&a@;Mt3%M)W%XHddl(bNUHK9D%GwKL&PY040gA(5LV6yL%pFwHbAvn?N^Wj&(j7S^k5gDpOqpm>#BOh)CCc;V@>JeFN=`-p7zvLeu)#xufJ=tqx$k2OU|$!<2`_=B3fO3}_iL*qouWSv9cs`UbfgIgWQMuqfFQ_@1TmV#>wMEBLASnf0Ykvo)r5l!fpkR-PdR-666i6BrgHO}?%3`T=NLB27E^dAACEe7xp;&(pf;t(F@I8B0_KE=#A$%~&2<Urg0joAAxBc?jzy<R*Q=`iUy=)6QZ8;cidle6o!(u<HUr5hGh~Xb6%0STRzmQ++R1sl<b=szV0t&FHd+9U`v^oJ@pYt}uH9Yq8Nl!Htqz{+i-q87b=%dDQ^Un8_B%xx(&ap_x<mMCtH@bXay6Sck58f%b3-7RG%3O^&{&s<yZ{rl{yJ3n)}IZTYyBm@+ABcVJzZj(U?dg7vW71E8TYQjy<=MdYn$#!fPX)Ct1n4<YkR(ENOz8q<oypAcUwfSIG|KM)AVkM)O?<YxkZc@RG8Wy0Tv2fa_g6DLWdq1U~I^moE^Kr-ZR)CiA$1_^ae9DR@_Lk!`^|;0m`4BBxP)JnticGF!k%h?;pR0e||0>v+qQ&EhCK+ae6}s`5I@7nX|OJ6Z?GvNmR1{%;u6l!WZ;(wqGK~&6BsKcOI&Vh>qi@UWwrZmH}~I`MdUDu*r#HE#RAb?`>h<`j8UQp=?a|wl{s_8`YP@Pe{tzR$`Wj3!bOg&uCW#?wdtUlbs`Y2}HhKnF>)t>@JkNCGMo~0HF{97v^7rO#2D=|4|Cw>f6c@8_AI8z_z)j1qQnYF2xo{Y*3P@`D)F*V&NNLUTvz}S%}_pNN|hF+v!~)ii7VaXk3L{#-Y9zIxiC7e^nQpGZh4sO_$=_mc{6?U@JvnO)=WkoqGKMM71?_@MaFZuJZ@uf*CwZn^E&Kv<>vU(3``4CMmW$<jwFZC^E@Q<FWS3qw8U#;>3;YI!LJy{fFI5GiIkoG5_p@q$lmR@Xc_twd}qQ?v_8`ImKnBsQm?ob;LU')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_common_in_nested_lists(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    assert set(out) == set(expected)
