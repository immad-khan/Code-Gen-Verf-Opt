
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import snake_to_camel as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~#rUsGE}6bFGRAjB51+7YF-Vr@rg!_fMF#tf}sCWKfMp=f7&2Qo<@+=LJ+*%xPg^~q76ebg`G7igdS0)BwL=<eOU`|s}EyZ7b>U*P`PyL<MW-#O=Z&gS{?(9qD$k>|tcAI!9S-FnLf?M|!KagN}0$-6I++b{fKuh3yl$E}?@wJOYzaRqwM2F}rmjv8)_kDe{@r-4r{0RR*!E}}<zL0$(SyW$UL3!vffGJZoo0tNn@eYwzUopyjI9{C&qI>G!SG(ZrP%mQ-qG_N{tt6Q&j0H~g=t~y8UruXq&jy`@MJoP_%HVoiP!W^UDw>tZ9bQ}F;&oXWcoVxqf&dFY@Q$2yx#a4yivSH((S#|c2bm*!;uGqVYZpUdfvE*=~>|e6CivS#*HoFZh+Fr{&sqUS28&8p#!m4N^*8$k1!`6gR6>$((hRzxQ&IV1vznRA72Hs0->M3mMNA!*jy6PFrHCXFSY^`ED%3ODY6KM^o%zj6mU1whHg4YF=$R-sObd@W}70n#f))Z)Buuz*%fdao{W7f=jl%)vU@n?n|OEQ|bzZ&XgTBy*)m-Vg}gpsn^B%2gL-XG0he~2DwmyI+K{w%P#oyEp6zP%`huS!z%dPlHkSRkt*bZ{%{V%j>JZ-#1{IX=?mC8A5=k+6IOHbFEvbHY|foJJ9j<Qgt}GKK_i?ZdHc{7(oy#%=rizGm3BvhfSYXlXa^zzbhF4c9$zc&0)xB%jG3`E*{R2nG5!#*yNN9GgiTGBN-@ksX%GR*dDhb}{rJMOg}AhM_c1P}=Jw=zOWd`#aCwZ7`lBB$UYPM%PFdF-F$DsiQwn>+H!A&GJ@$Q-kkODiGy99Q>mIhs;q>7NX@fjYBBTFt0j;))C&~u}7n50N-HbB)}4c*iAu)1&x<X?ht5|>sxWtNhKQSD7wVP`lcD{C_Yt_!2OCogVaK}@VfBnfgB{2iBj-$A^w6~7%=;B{_S8ue>Vib_@Ob)pn0V+9LaB+gNYXx77Q^#a&uhN@SK1NLWVxUUq2LRLftZuiFqzrQ2RDIs0q0<VSGcS4;&GZJ3+!*6QN^*gs!Gw$1SBEOcd4m9*^LfTusIa<Njtg?KzYKq6z*w*Ts%)ff8L-C<I~4riO{AL$rM0B2ZL~fh_2ZkG$d6oSmj?tU4F{suK^4t~*~A90?Zz0p=e<1yb@F9TiB&RrcbcK~O^sU~F3h!{1{$9zgDS5?XW{l(x@`_gz%`LEjkqpocc^s}95~^(#~xxp<}iGG}S74NberXqs!y(+*(n436fZb0$=^bXmdrc04gl1z^~<Cyc*YsMpfjiAIwZ=Bn|2G#k$%sFbiYF>8H29G(oa{O~%4U#DDxNDW9+k$%ccfY2h{A0rgRLJuO%gdS2>JZ5D@-`U<&m@JcB*#Z{cDhuPyu;T3v%3tA_C%YPPnpVLTv8!8@T}8&!BKPzRS(`Rk+PFcRU7=l;HXC)>p&}~XmYEzDSl@9$yCPG17vgNRX<9WBZNjOldId^ZbdmzEfxen7vupPLU-I6|wF%Qk3Ps|%wu|J7^zSlLK+NpdR~g$IY{zO{Qzbte-hsnA%<>;4%$?a9A}2AEXO<&>$*wf@y?!yWLY1PzT~p7!7uqMe9ols7ncF1yqgyj#ObA*2Q&XEpJm+YeWa&lAl1Mui8#pj+Af|3@x9duc8xIo$ZQksO%^R}Z;2JnRL3UC9=g>?)<Z-2-EIhcr`W&Dqp)}W$1JPMP4n&Vh%9YPWGfLq-r7gSjhL~noD)4SuE{yL*)((Mg+Jdm4a!NyXGtZftBT)!xca@O#a>7jR^R&FKE8UBi9g7N&t9rl-GF>M?b^CEyxQp?ol3Yh-xgeRNvaS4~_QnTdg%nPfev!NF-L$N_p2iW?4Azz_q5+V0n#*m+N6(9Wzd*O-3gG>_kfz9O>|<`A*ajf1y1RkB-IeNLV65>ziF@7;=;=5%)vEomKRrnY^7%(ln}k5k(N|olB45gyD_tq|P`$iwsCo;^aITzvr;*@9NnAe~??t$q^H#BE<^}!yLEIMEP99?n?GLKC;Wbq659DmMmM%XGXM?*bu)#?7rz;r;$cmi6PYl4IxDZUoPTeF#{;(g@brUlAdxZ2wow-XH07w00(uxT`hZnMfc&7NfPQeM2wY6R9F&yZpfE8k<X<%WsjhG%cFXtF+G9k^pCZ!o{7bVjy+4NNXgy{W_!`xe?S&(O#@!ZyNY2)yqj;>nA?K-+*?>>%`{FPsyW^H(Y{uiow39@yCwZu9yfu9Rt-jFDc<w**Y>gQD9p9<iA=pXQvR6zb`AJo2juH63D_}u=1b8h7RpZ^JC1LbDn0Dke;IRQ9bZdeI(hyMV1{BJ7')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_snake_to_camel(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
