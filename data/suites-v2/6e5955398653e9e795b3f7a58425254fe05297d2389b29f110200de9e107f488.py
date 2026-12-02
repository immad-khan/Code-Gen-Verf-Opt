
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import text_lowercase_underscore as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Q)%~BIV5C(!pKsi|IO$)^+{*(%ZFMx#A!W^K=la{u#o5TbJjD#Qe89eDpPu_h3_3TT)(O2-Q<xJS!>Diz8*~~&bg$&a@J>5NDf89Ck4h;?6EFBKh4}Y8x7d+Q>y(f;aw!qe$Xl-JFEfR5Yo&XhwIy9gOub>5OSc7$V4I8itTkr-t@D{eA3p=n2d$14hz~{$I6PL<1sAP-Ety8H@D$}77UAljd?&g~hhJhbDO6@>aj50m^>lv(;FJD>!cmSTa2=yv8cnO-0!)$Ing7)&7!w(|d!qZGub;)6>xTX@p&MJq;@eO4N*7(vmB)8qq;XNdNovBp2kPA%q0(i6^J1n$~AbYPU6r<4i72?)2Hzy+LF9w0oGhY!de>riumRh-ql}L$}V;}3<pkV~p`W$Hu<0ii$%2tDOUf4QEbr3N>i2WzmrM~nT5_?&N|4ub^MniW;keHJ@QkvSOy=A27gQlj!BbVlwHqv}tIXa1yH4sMLl?F%<62Xza;yf^~gx`2E`KFgegBS09v$0u(d7%<y+}KL<VQaPCK}-R$fLlRrm6D8j;Z@u>GpiZ<iLPOc1)48GS=0<LkZT3im94$x86C$6(D=s+$P9YnQG2eMNzfn<Lo1O4I}dzDoB{RyeyY3@lP&mu#6zHRO+iC9V!}Ui<4KVv%Jkv>Ji77!TFw%U=SK@hx`mM}g>@Ec(0(69D1#f5>|X3#QXPW$dnq^aw0PWE;N7#Tk#CyKK_)qrRS_m04A=ThqC%-r2RU6b$=OJZ3vSDwb|?@VNMsi!?V40WMd`a0d}*I7U#_rHMuORmAW#d)s<8bO5Q67sp90GUnT2MBJ?FHj-17@&@&5Vn^#v{yAECddYC_uubfL4MGF_a)!%%{!lb1;f9;UarcS7G7vW^Q02d)YpL@hPJb@8IW)-neczfK@a?U8WPd|xjx-L^ANtr_)tJG#x@JXI4Wl{w-+i&xx2rmXDhuKwM1)mBm)r)^OMPx8+NCb=~%-iokT-VHJ~)HS6;QrNz_tA2glnJYGjg`x}ohT;QA$Bq>-o~Hli6E%f_oKZ<h95R<KCe)LxK41iA#BYhUgZuKV`SE4XuqDautTC4{H{KjY<-abr#l4ziA9yE#cnKS3%^ZOBmD$*bJuRM1tG4i^kp!4&d4$Ey@6*OMg${GH`q>+C|F~)IK!EHivZ={Z%K^(oz44UXXLvXeQPnh}`c*fsHYr2yUpoH*HOQ!B')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_text_lowercase_underscore(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
