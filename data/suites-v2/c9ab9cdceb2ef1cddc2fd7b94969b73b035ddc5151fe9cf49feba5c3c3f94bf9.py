
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import len_log as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~#q&2pPC5Vp;ae{eFB=_#k&I@34k6J&bGA&1_2k`vj`V4zr;I(pRP33!VN39tkbNLWrUu^o`K`{~<nccqWtlgZ?p^D!kKzZ~)h``H@`(*!$@KOXUX6YZV>0>zv>y64|}p8`As8|;A1Q{l9qV(+jAaf}@@9=nKqExgV<^M^Fq!2`nX-!y;5ehiZx3iBEN;<9|v{TW6FJc|ywOUFH>`z(e>Jcmb6e#0}Al2yv7927#l*uExDC`yxJ!Os<xgBLJ{SqKvH>NY)Mf1f5V@C|zyZgPO#n2f?6igqx^^IepK?Uu~<0+JobQ?kegf*gApNS*;+hf$WLS&G2^^-!$&rB>xqb{EKn1=g4Jr5cngTx#~svQI%jXp9ABj#LvFW9QQki|A=^ueH|uG#iQG`!q5R85be4N)tHws<ZV5WLppyU<<Ed)2}{dTco>l1|zQN(iP2g3@EO(grc=h{)L)o%!k!k`bpmxxiAxyTdmnrrLd%XI?*#}BNlAadV`N6B&qF+PsiF5zomeyWo30_o7Vh8+`TJZM&6a&7zgrc5^a%eIB8LFSiMuB5macfEK~g`0$m-nngmY)OF=e_TKZF>;94?3r<xIB_lZEDJ)K%ry0c0X0D=_J|CyhyFV;#ov#n<B=Cdy&SS5qDhVnCz9p(yoY{HdRU!Wf*s#GQ2fF<##ER6bq=t138cR332J;mv;H!cd122vFN%Sm~k#|!dBk#YnRsSdj_RH<<Owd2roo78G|j;s|+-3nAN>{4~87%QA9=Ld|ka58DG0`|Q87u4yrG`b#LC^Z{YS?mZ_>%@;hH(wIOC9yLpu@wyOQv&)+B?Ef-Rd4rA5_XDG*{pQ5F!Pl6O!Q*WPr1>GDp87c3~QG0D$^b7Jfu?m3%_G|vt7K_P|Mepea()K@S~+Pk_teSU(4mdDSK8_7@b{|LB|Al)N~e0%3#pEIj9>s6FWVP%&v$EI+PQTN;mH&TrX0$)!jASSXiR7rnDiy9+u%X{a}M_<h9ds5|Qq1FhkIEcR5w_ehT9DK9%N7{f3Ew{h&~bO0)0z5%W=+F{l)Q6fj1Y&kGBWgoO|nck+qFQ;c5Eoy{iayY&r4Vh|4z=7Gqop7+$+G#^NF6o%w)W9?NK@m%kf`r=BR%lVpaY$-P`J9(v{?K<i-SVVb%{w)4Q{<}@K7cz6Hbh`t!r1DoRuUfruoztYpD(gM7f;}2iCpQD;cPMp(bfISWq*#N2*C2jI09vVBlq6Z!nQRA<{WHtuq|?${DCAjKtExcuSmZT30xs)ed*^54B6vmLt6m(^$(3lf(qv+3Y4(uC<5i5S1iI7u1~pCJdG%*C?XBCM{I(O^y-e{LSPG(GH!SOrp5C3E(dgX}op%&J7S%JrY)awVE{_MVoo|>Iyw6&<_BTTb!Sw#2+**@62!o6;pmxoRl2dg{$7M_^P?~@5Y>}cw9beL)U74ON>EdDGf`vQ{RSwv`!;-LDq|_gEiELOOs*-){7;MB${{V=BN|6')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_len_log(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
