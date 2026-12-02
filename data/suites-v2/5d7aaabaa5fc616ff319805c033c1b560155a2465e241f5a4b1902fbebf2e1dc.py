
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import extract_index_list as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Q6O=~4ZaPsEkB^z;{L{=6_qUf%>Sru^)3MzS^gn+QDu%3dbpu`+JIEsR}7X@#g^q~F?!JDub4+`Fucn}rhfLFnT5MT9Vs$O+>^{bwl_p+Nq@4W7+>gww1`s&`p50WIgoF1l=fA)rxrdpab<p92*ugajwp(&slB3y!S(3AjN0&oeyCBl`<4P3b*!3_`ue(p@OQ_`4)StzF|8Vn7b#ZIAOr(is(R~;{%+|Q10A;sL-Nv4@d+-5d|QQPN}>k3<I1%1^SXzp^DIHO~tJPYUsWQ1t5c_Q3$tpgh4c%|oAhlrN<g2tFlUGy$}^VJ;%y`(i0mb@~=!2MLyTWSW{al%hWy>p<{<vo+8y1TVF=qM2;p%V=vlq1?oY*VA9u?^?An5`IOEX8e8P+_yCjlipWq1nK`WkecrII~6T4xv0WaXq?*JIwWOPcjzu)WW_h4bGH_9EF(hN|R<w5pIZ7B;9odQ>{XC4w?s{c@&zbaOtB)q$S9|x&+OWIBEt=-?PwMhvp6MH2aD9`)%9seDdqxZNuovuWVdHe*G2v{jh!V@yqu9RrB{p(^J(%BB2>eE$w0|0E<4=vKpu4p;i&?tOqv@;<{qXqs2A{cM=qHc|M7-S`j8`m1~0U(5(xMbvozqXiE(ow}J-gA-2OccUmjx!(}4s$5#xoFJgDZ^QYC0oD+|t=L#Vgn66dY5ceICfoGXfz>Jf=Pb`6K%_hn?K{rkAB<#+o;25EKxs!rHHzecy3X0;x?4`HgdVQx(=YXpUPEPe2j9-DTXW;ANq&fKe`1sf?)9BT~?~|XLC}d;hg_(O(6B0v=g=Jy0Er2Ivvh3*wqKl@qWuz598-?m4XRCes+^%nKDO-VXK6eRU!O-YoiLPa$*En1e4VStD9U>(Pd14}^S{%J4^wzEqkgjFuHXArkQOKn8J2yOap%sZuQdn!tZc7Z$CWnt_XFCu-5%GRDX%UI`S9b8k8eG$=P3*J$Dy4IqOy@j`7j@hq{X6yJmI=(xh-*`KJsooTE#$2wT9-V{4fr!ogJdEO6d_?r>7YWd#qiYv&SQu&PCTi?ltT&kg-WNEqY@AI;^8_(_*)?f?`Z=*H~3W;fi135q`nLD@R?tCELWW&aWb1D95BU3Lrw798AGz^a-VO$<beUB(qB#>`e}ZNXKzsyMkWBClB4l0Ai~FJy|c*O1$SlbTt3Y(;4^SjTF+pudK8rQdNg^0%M;siQe{VMI7lb7_`4A%R7K%RTa{{k(@{sDqmF&^O(mr)(i1)T%B5?~tn<n7yG)5MHdv`?2mb2x3ux>={moCG-hANdtsSZ}p)0JbJ_o-}jP5m$Jj5tf90*5bt|p0bK&qq`Cg99<g!QtfI(CHBF{<YBI-FZaBgicAR_u7i&1^4RGnH>n^F!v%mu*`=ot5bLo2orxX;5Y~4%$^e?)#&DDqj|)o<1uwM!4B(tk5qJmu(1$;^0Rpgd!9xs50PHPEuLcn{pg2txU@)mztk33s_(L0>mlZ1sEnCQ8IC<`8xHYftlYILw6~ubA4Br)Wc}LfP#bgt@2T0YK~m<?6J)KUbvgpyaP=M&AZUN*DPdi7gUr|_%5hY59LI~4sFXY22RUPF0-S$>*8ar@dW?d?64>4SJZn+-pjWwM$9F$0qOA)ndmXeN~O!%F_I&->X%_Ow@gTyEZXhxMw48%R{<hM;xN{-y7;ny5eLlJnf<!Q>|tGC3iD1v)xx=)XbTL5hi%_eh%gA7KfbVR77{EhOYS+U8cu{3R)D7|2RQ2ZW4YK$_e|E!L^yn7a`KgsES)@mig2FXl+KQ2w!)*LQ4`cgj10*{TT$g5h}+8@dHi)#{A{l0F-Y*<)P5P!u1}LaPQ^ZxjC_3a`Nuwa{M>l|iGN;s@$iM+@&3o3|Ge?hx7WvZjy?&7{u=zbd;j~pW9s?u)_33E_r;BIy9aO!0AUij7I;dan9b78p#V4KlC{7C2J9({UTMC%^y$Ki3SM6+T=PNCaOG!BUv&7RD9X0FQU&W^PLW+AP`q_rMJB?JR;eC8=mnR2Fx&F54-UIp$@6%sR_0DFzMipy)b4x&i+{}15{--wbE44HMIX!6<P9bn7#oi1!XmPz1z<=yM~~)T;d^F!2-<`kS4caCk?GVeyUF>4+j}Q!fR5@_Wb8{6rFp~)|MjKzGtWVDF=20dFDKqNy+w%6npp*iZavzYP0PThh_TTSP{Z{*f5zueXVYWzYwy^_nAXax(Gm3VU{CYj#5cf5W^By+&=?>6`T7p2rvE>!?O`J')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_extract_index_list(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
