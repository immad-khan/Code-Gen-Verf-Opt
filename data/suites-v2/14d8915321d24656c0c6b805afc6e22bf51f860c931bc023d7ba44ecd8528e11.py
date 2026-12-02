
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import square_Sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}4%YfzMB6vvlak|MX2OO}a=V~a_(p`|Ok@4JgmUJ$t~u84|)ZSRzhlH)Ms*p9*I2P=s}2aADmY9jI4q@x9`V;9o6shK9#E^7HQZAlh3jX|89Ip;i2`KA59&ivm0{NHo_=RD7HrP5$9n8L1vjC|>#BY)h6;3rj?hct|+M`aq$S|`yU@KmL%Zks2g{+8#cLweF3U#hxI3wB=%#N}m4PpZDzt-34PEV<j>8K5V62*2Z|jp%5i?Qd{BWk@qz87fjOp=0?dcgjb{PFU*=bBPXrS#NRIE!u2vveXdOBgnV0jD1HD-LQpe4AIw)5Y?8P25SCn{l4G&>_lz$7=t^~)HnF6kcW0Iv~Iq;wY*qun%PJ-lyj;=*5&uyE$i~TPV4_T=+Q)XwlIw(s#G&&2j51f_Y!^jRi?2-mwd?S7|x8O9^xu+h^cEsFpFvG9#xvfDs))2@o}1_K9+pHeV2X5!Hhcx2abv}*4LsoVo=xzBWSmpr?*JjIP$GILB0k5-MlE${n^CbE<<WQ^a#J{Jj}PhIl?Z^SAPbzLv=H_uOg&X&C}T-1oB!}YR;09aiMm@$!Y8`9;wH7k&{ti^ZtDj^);yNpYjAdlpysD3yCL@@BS|CIGJ)7>S5|eI@L0h9qvP_6kcHMa-^G^)4Agw$gIZlfg)z6g+dOO*2m73a=0HIybYJR<1o-VDu0o+W2oMiy<Ed;q^oPpT!R%dySi{!{?B4&@#Ij{#&64m^RArFdf};CeBSkEQM;p0$e|SJ%dMQc77q0uto~}AbS84Z*SGBbfJ?kba)G84?YkKesBWYQT|ULVtweh9`eR(f3Z$7U1e!>_9Y4zs<A|R7lsmov6H4?Sl(%{TYOifcVP6Z<=a0oQEk>Gr=uxH*(A#QzxrS_{MYRucW-3f*NAC8_+v0>~qc-+b3~Mt%+kL}&_=b4*&H>sr9EiFuIxIwo!n8^3@HgB~-WewqX`|+#_Hb<+YZKvi+4RzjUg_5+ALdrl&^)+J*b=P(sORIJ$_{aNmZER^*)&dPG191<$xIg^t>_i%wLovaU2kiCv9|=;lJV_4&Do$0eJlI(@5FSRP+4Po>u}QVLcK}Q+Zl)Qg>-XHpws=y4?H&~(*8RSbG`GCroK0k>s<_Q^LFR0ixzjiFi8J+u6m7FLo(DbDKer{%C{SKa&7o%`PR4tb91Kk+N8P7!W!BqM{^BdgM&TU<&d_z5VggA6L(QS4imUHtqUAxb(Gj7hkVrj=$OjdrNPr3|NWQ)VsF{O)Zc6ioE{MNAqO2AVp6$=2a$ST_wzJe!T&zC8*6V1zWPMe`bw|zgcLe&&II<=keXh3lI!h+-p1A)w@STbqIOe7JUdvCUMe%PLkBqcS4K+?+Fv6R`e~~%#TuN@KON4UC;')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_square_Sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
