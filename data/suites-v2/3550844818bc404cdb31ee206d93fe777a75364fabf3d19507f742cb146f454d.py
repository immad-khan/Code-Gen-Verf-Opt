
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_adverb_position as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?R*>2lL6jdV2vaEQCYcxpHhe^>Sun}Ydio`9l0B+$d1=<Gvf~h$&Y0+Xbq(ac2ntXwNAy2(`I4j9WBPtJ;HN%;6_j51x`MlHV9CSZlfq$1jp2m#wxVU|r<cyrs2}v0vS;$B_E)KdgIMbQ+@nm0~JW*HSB#)A5DlWqf&IpCS3pyzXPg0g1boo`hKETrheOd$DnNCIt&!!WaF#(cB86{Cl&XQ<yMzVy2$pup=TX<#5xuTICgp7WS;)2jgKt4>P(=mJpdpOt=B>AK?C}ZqB38Ofcki0AGl6N)OQ#f3ZG>=A^L`<WYO>mJ#@3Vvj0LPQ*Stwuw%Ew@Dasl4zp`zCWs=TjJ?<uvUiVPm!7Xbf7JRqZ(<%H(6aCMWHG|C#D`%5o>{i>>9`~qe9CW;w0Df>lj*vjx-_|TI30XmY8jV}A8u0kVijd}c=hpMcFu9scFGGf+HjI~4%vmAm>(xu9_8A4xfng<3Lvd3Iq2QkjZkyo0KWzE^h<ZT~Gb6w}*ILn+~;d*XE1lWo2+-wWlE7HePj&GlVGA*l+A!}`5V0RjYEe>0oin+Wl+!b=|2Fq`2)G_Xw$~9_b;m}D>Y9VhLC#!P&Sp-P!o9xcYt-=XpAHrM-t)ibA*Dxm&X+EL_l(H3<tYuU}CgQS=()x`K9FF7;P={;hsCx88K--fE9|JlXJlk&6!-uB;ku04d>t%KtXC9Z5RGqEBjI({j+o?clLAwx01t|im{Cg;qZd6O9t3_rMeJ&J5c`MZZY*z@gP>itf+z5N@9o&+Tbv*em&4o#G)@=Py79*>hf83yg;^l9W3~PAA7`;vNCJlRHaMI7rZ4_tm3r-Mb`NT*0y3X?zezUAcWG1w#61(XPbaL5*YL6CQ)CA{DD}UP4%C=nrKKZ{>p>rd9_rnxbY#MRyE=XOke0>EFl|pXY`$c2fL(siCs22FsqJk^3`5Hf}PqsQ{Ek@i!1IJgImBj=TITK6|oI|bkcMZ-~pzjtr?vVS%8v+BE*vt5xMhD(97B6Yy_o_D<v9Z-ZpNWL6p3%2oqxQ`ROH;g%cZ8_>O{k`@L^x%^S|f-^t!?+AY53tPbI1Ao^nJTj!)F4%k`jK@c0)!lU@o`J5Ah)3NzPnO>;|E=+LJh@Biipn>EH3cW_dGk3>-PEw5g}F`fT|}yN(!yfj9LZdGm;htXGY^Xo|0x#lFGI=MRD(sx2WZd1Q7S3HYX*rORzI)|bp;Gfvs=^}as(awQ8EzJ1}C?@amqTGM+tm+A0ZTGpahiyIuX^q=fwbn@Cr*eYLr3g@jzk7(wRH3I-yT18OjF;5n}kyWa>QkLcQ>LF8$;B%wKo7R-d+jD9U6VLoA^r_?X)4{?Yv*zVYk8<ag_V;A9B7+U=k&iV2RV9A9V!e+HkJ(9?K$t=Q19=F7y8')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_adverb_position(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
