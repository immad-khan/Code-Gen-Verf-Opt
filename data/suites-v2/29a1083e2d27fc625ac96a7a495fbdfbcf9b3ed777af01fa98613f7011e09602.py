
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import count_same_pair as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~#rOLH7W3|{Z9H|y~$wwK46I8<_=664re?A*BGE8J2*RZd)dp^Et(9QaxMhx~#$lPap9c&s$E<gZuV(>;&igFHL)N$PH?)skl3{xlkmo=@J6*Z;nsuSvB<gnm{NB2yyUL}o-D5Scr0IT1p*ax6aySF*evx*`F$PR%~u9s$1kXZ=_Gxh6H|9^Lzk?)^>orcOrvbjL}lb*WaqcOW?CI3)5=hKN$C-TMRE5kZ8y`(v&8?sw9EL_gora1NY?>IgYf2Qj{{aO&n-vx^M>0WLF+cMQ*Jbu%yl&$KLrqmX-Z!Oetsic=bID4e3)iLj4FxGZwbq3cixZYI1slIey*b~j?G7DOHsc}C<5B3}}@b-40VA_OVVh&&?l36WDG%MIb|)jtsVmF#=5_WZkFh`ihS?<rr^_vmT)lw>?H1*zYtcd^d;=~(7Blj#=D$RcRu2;SZkw+gvLgW0<Zs9-pUxo%glJ#CosGm^$5Iiah=MtK$Q8n*s1krQXo>H{Jl68VV8$3&KnO$Mv_PsJY|iH|&Xep7uz<U42I1~&GzYa%y}qxx|}^^weLC6ikkD|YT?Sbk3ALbSdha!KTh$V(?`ILQo_2}r;)4V^E1HIz_h!|kXWj@8J9i$6sJJ`_OT^Y2+G&R>JE&QODFkp|&?jDg>ZuPnm|viTgWRTLh}?S4Gm+d#vLXRu7=Ky>AYOFHW~QkKvA6~$M#_Y=PccaWc1V7`LW+~+)(EA`Gq9A8D}U@=W{!8nKfqx2dq()lcAYvQcq`IRK<S>R^Nc{UGP&cLDNTApT1cr$uo@zRMJPBNa8y3-gM$}#R`469L_9HV^YhK+02_i1u9sAOEb)SX!5g3*DyWF1z7@0`kngyK=25NiwfGz*NYW2FP<z?lHSj6owo{4`0#84+V5E7*^3z8q9CdVRcvQZ<V-HJwW`KRbXlxMkI!!-2`)iJ%g~wuF?t4DdbZU|iJXv-X~qZ*uNqgiQ{|ine1kAqZMK2aIt?nk4mHgNGl>ebtHsJxilaG|;5tLK$c<o>{@V8H|e-Olmq;MT1E;j(oMDn6LWUFn9=DzBX*Vv!Uh$*3ewsA{QJzJFTp^8G>hL&<-kNTS!jsI-F#*u&U`XcYHCZWSoF!F|TJkPlKRQ<<zadm0`ubc?oRgn+!H4qIy^6oOLG8I`U$r>XnA4A}C%$hHw~qJthY1HwzEpLUCQop@g{J3^wA`H4ZS?BFO<8rM%Y!Fy6zY;&7?-4U%Qr=u^x&v6kWYFv@iI+ZM>p0pnr}*9SZwUOcuL6H1D#K6TIXILV9_oOAHC1PI1gulfycZL3s{f)hQabB=U5ym<7OW6{uet$Q`Rc$~_vtW(x0dDfBF=*5l&8b9W8!03U8vaY?PKz+-@jjo?4=nQW{)10^BzzVNrzB28|8}fuD4%#apv%!WZ1VeP(XjXFFvpn>K{iyI@cS;)+%ig4L>jT5!QyKXn5q&W67zTOPSub7B+OuJeVKtvmWODrTwKGf>7+u~9)(aVaexOg}#qFKY_s=@iW<v?ZmkDa-Cy8cWwr4}{NcarwnJoRJ6^GI2i`Pd*1};=>M&Em<;!t=z!o^$p`lUcGQZP=c2~rQ{oAzwzKHkAJ!P#i|{J&n8K<_-BMW|2YXCP7DP>8Y`efz?$jlN)y@5=ogL}>H-PTh$M@R%%c^m7KQ{F`Rra09D1<JSOnBO>%kKub2<ClACer#MO-YLS7%dF8+Djvr9lLkTs$2J~78XR;E}r`VEGsMQXRJ~h4z)xx;Pl6x@8*d0%-n5(a3{@Tw@t+s#O<i!ZbljDqpl56Yh?ch`6^>%6)nY7}-+(cakYgpeSji)$rZyS5~;C2t;jIQ^!%pkQL-3&Im-U)5yX)YMmEW~6jt1x}jrRUd?JkWCQeJNs&US7BbzeHLMDj7q{zM!ncN8_rM{YcW*j}**$aj(bUE!3eWn**Z*_Ilz)Ll)Thj`aeD>gVQfP^6dFcNM^ibk55!uXmaVHa<8BR+XIE@5v|=>QI9Nt+`_ibsQRM(Tc-RsNTO4V}yE``5d*ve*vLzLX`')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_count_same_pair(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
