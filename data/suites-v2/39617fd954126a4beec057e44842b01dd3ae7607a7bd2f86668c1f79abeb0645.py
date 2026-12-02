
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import string_to_list as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~FZ+l$;(7@wWpnar)T-8;3q1nR1_icQj)?plk~)~+H`R*DEa4>H)97(17kOjkGJg9subf*=Tjh=>p3g9!dL+y7*qOwM;s@|}~DY%**6utUG!`ObI0oID;C3Wdvyj~DzOZ`D4Yel!`YwlguE-e_cv&2BLO$^dwEgxqCZ>qE<(y6W_iJ?y)xJ9T`}?JfpTi9lW%Fi)Xi$h!QgV@>;Nk4dClgnF{j^At*F3@3$d@Z*&IKj9_Ys;W}O$v>oH@ZWBeaYTQZK>`^az?RAmgwmUuZd_Aa?d!Yho_19O3zh<+w-ivlrGU(i&$hq?+Dq`O(_aJZs^Obo>>R6u-qD1(2pcu*jm<|rv#(mNdO+;x5}k{kW3R$EI19WA<ME1?9}nOPC0$}l5&tpGz?&*l@LX`R!cIz^R$;7(euZ;14~)<&n^Lb(r!<jMW}zW~oyQK_!J$a-vn)avQ%;A1SHvS!yEUwx9|53lU@DOX^esd`Sr`KG0(Ur23FsHGap$!?-Oys0RtB;(*JzT%W!qRtNeh?&P_dM%A8=YW6-nTV>BTTBwc4Tfm$<O8v;=I2!<a__d!EB?_3w_x_wGCZ>@w%<RvV~SFcqggz%OHX)rZF>JwUubPrbqgA-DwS8m3=p1-ha%5K`6PA{N#ubE!g#gpsqkRH2>&0c}o8^XQO9cNYuZBod&;W8#}Um`w@VFhJG~j8yLr?!56}|E+i41MnsnA<G5o>zMkC??e)$6i43TlgIZ!lsvb&jI$?UsNUrBfThmF0eGM1b0#+BdmB4%orWi<C&6_M3}tehcO|)pk8(HhYRDw*;=7ujePVDkt3o?s*7;FkcSze#gE2-Wcn|wzPtcN2NGfueb<91Ld_(%wn-y6?y~`yuNwz54?qk)TO&yd^U{Y3GVN`m{(U61SEfx5228?`2lvb;4xvVq4k4@SYqoF2;gAaxh4@S^8hu&sFILdH^G#Hhmhwh|rbv^+V53!0j=1A;trYLjgb_3rNDx*guKv1f4+*b*&Ew(fgq6TI}x|D&{+mP~xa$k@xH%!^o{boCzA&fySNd3tm%KZ;;Vbq{7`XSoG=o+;rUi%+%t(?gRtj}R2Ny98PxdCMNJ8tJTAQso>2cljNaqhgD5-t|^xx&`uuQ(-qvnn%=S~tcvG+g=|2~rJko7(}nM}mW)a|aYd1A2-ba5FL+Mq0)iH-#c^;7f88x<YS4i>z))I#`L2lUo>(2=;x3?c0D5sKUS|BdrXWSI#lAXEjHd0H0%Y`G6lbaO4ZD(Y|lV+#@bFmP_Qexdxs>uar$`Z$;BpAr2+t9!>WaQzKCi+k`{S|B@?Jc##0|6?V*yFg;aht>QzodHVP)x>HY~+<D)cG&w=Pud(K;ne5u5LrtgU^^LeL;N|pN4EkyU^*c;Ws2Vu=J$Be@$%D`QKPF$*%rp9CbxnspWw2-N4_Mo+__Jet%DZFHKa&3XF`;xp+>cn?Rj5;6$xLbG2Z$urN{sES8CDG?L=7Fk6hQZ%u<nLjW!cjss*B}pb+H=1E4A?@l*zXEO0y)-w4Vzpn`F|G#wSAluUG4`JEDOYZ6G#VL4M&EhM}<L{L0nrl-BHT+)&VT^0A;}(9HiGqigh|Lj0@3AJ{?9r6+3MKxa!&d3e2#=O0oTJ{IzGZ2gRLtbwJT={Z%4^piea{n5rATr@ZS#Bpx=%a$Q-TYupY>-h`&$<}ol?u}-!&o3@ulJ%)xpkJzDTbV*R@-0=$poc#H{f(ig_q1{H$69j!AME05wv)H>`->y#{c94|vv&VFl7c>Qwc73W^#rrX8Ry@?sQ&<D|HB#')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_string_to_list(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
