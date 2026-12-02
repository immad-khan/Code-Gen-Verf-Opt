
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import division_elements as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?SJ8l~>5M77+QGy^a0u|}pq)D9vSXFM2GdQ(wliVP;apS^pBOnMMbpc`nDr4?0Im4Mp?r<FyD|*&^9KQLIdid5f%_sNp%73+|H_u<E)<1gxcs)rwKlcA|a?g+bW|ZDE(`T0*Y<6D=`K_NhBKzs5%TYQCM!dZX4-4`oN8Wn8cmDCwKi*Hsqy9r!bl-90O9l9WBn;XAz27E}8F@cM#Zxw#!hn!5MiKeXbzu;ZJA^R-m0nra(2KbVk#MxY0@I3F2^&&crJ#{#XGA{otqaApz^32^DhQ>OjsP%%BjjJLbp*wRYakoPWj0P1iFQ^t4%atd$ItIP8&?s7;4vEmWaGfJ7mJ-08<Z+bY)mjukd2rU8CFJGX)dWxPC;|rZkd90aU1ia_9quDVPY^?q&Bhiiwu4qKfjc12Dx>TT5N;1-U`!dtFKRnX(gMOT~W>e&t$GEhMcOKrde&cJBqRj3$i?sCE=WpE@`Vu3mT(KG&oL1{gDQ+G*l-;ou71cMY{(9nNEfOc86d@XXJz{MVN(ND9x6$n+VR9YV;B8vtz~-7VVIor#12=@Sw7_ZU}hNmx79hAev$v<)oEvN!73HmUjlXESRgRrOI@ZP71ON28+O6#7RL7jOuMOCFs%68F9A|t{7m>Ww#)IRaL=|3`z>BY^7NL@!fw;2EU~euqujg^T?E1hJv(e>*_#6nXB~5vPLCAeU>0WJtnA+psGgF4lwlxrE?PNscQvfD6M2e^ag!F`u}*A(#l9Fgz}s~r%5`LkKF5qur<kHH|Yjng~GY3)LA44EvO(>IRccfHkY;CMQ2Ej{EE#?#)UZ-)4zl-1nL;5GlBB%YJ&x~Y(?c?`3-0aLpLL8y6t+SgjiZ^aSfAq)zpro8YIYRR@C05k#F<Jy4_<f^Wq8h4xUh9{$HvJc2eag&3#(_UV`tmymfRO$t#F$vm)|!V{5-Xcq-H=?3S~F`4gQ+#y7D;BdUYQ)FHas-P{%2gY&KCxrgyeusz!lN-ll2Wk4M(%3GE7Zs41>)Vp(`W9bXhmvt<zAgx3;^>4Vi>i#XMRxyR7<K;Qo3ioK6a|P${AB3i#WyDz{BVE&{Mdl3kwt?3hg$&<w7@pxnWG-H|Fo7+K(mf<+m7!6dl19-Pxl8^6o98%wQ)s=<n@MfrqP8DoWCRqfgrW%hQ;($ch3;RIKj8%0MqU=*S9L`wy2#~{vC&=P{dCeSf@ZSNzp<NYD?yYx7Aug6m(mX<6j7AqYMUsO*gE9$361ES(pj2;%D&2;DR}U<k_{=XOsqr70l4B+x6Vkx6ecJLrInSG9F3}wk}lVjkj|xT_|~Psmc@m?kYko!t;-w6#_xq;nP1;YV`{;RjY`q&|NN;g&hC*>{{e8c;cf')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_division_elements(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
