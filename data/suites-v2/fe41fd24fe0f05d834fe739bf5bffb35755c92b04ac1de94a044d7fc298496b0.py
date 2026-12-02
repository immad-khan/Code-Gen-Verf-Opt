
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import swap_numbers as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${^Ye@vBC7{~9+6_OtXT;WC`VE!hp%$B>%itBP$r52-TMP;-`3l$w*7)~p-A7(#n44ShEF`Le^0hTj#R)Q5qO`|m{5u4Xo;hi}#;0hDHo$q_jd41k<Uistl?)`k;bDr}&&wI|jy_GJPE7#o{!~TU6@R5caF+n%`7sTCwq{;Y5<und7meMkOba5IFI-b(Y(P%UrVIPbpfhJPg2<qb$vjlIVbQJUorykH$Li=+zo+~<#9q;ddGH+j3&7oL7v(jOuQOjli4djc9P&>0SVBM@)lS(@HMaD9Wl?m%s8V{Bo%;GD}lGhfEkd;mX&7m{2E;_R|t#vTpx?t86Sd*zGmqMeR4r>~<238b&8{3>@TX`<5nZz=Klkv<_qczJA9_I88tu7;2%Oy_dfZnB1G4eg2b2U1`={(STuU`+I={#6I&0>&R_raR4twGH6fOBs(a=HN2PiN?S`H7x)T=p3j!g`R7fo_+1SOglNW1QaQ&HehdF<WmHz*?e3DaLqMjq+OO$-$Ua2<s7Qb@X~`=N-A2Z-vdQM`0DwXveT(QPamki`6*HJB${qad4W*X`)KQ+epQq0xhA@RfQ(*KbCpkR@0@hp3y5GYNyt7uu9eLvBmK`r46K}FMyWOH3Udczo=HrEP<@Ua?oXz4wKxi1g)SW7pu9WndSSG$j(ckmD<Q6=4#L?$NC>n*`7c3N*{V?HLM!P`loCuOl!GXj@+$<wT4>No0?a*j+Wbc`c+u3ICehir46vw)2Jh4XMO|pb;o#Q_{@3>)<!jJGB0my{b<r5PTy5&|IxNtYbJPpZ>R6p`>-}^V~E_=YIQN!AZDlst)tJHJGh6})FW@$YHF+a7PU)Fh0zZ|x6;_p*45{Jan9|h?{ovKZPePZV^3|>6#EX;1nVPh4PuY`7<9WvMc3{G-9cwK7`L>`yYOk-44=T-<ycGK$%3)MzA{*!!P@OocYp>yQwwObZ7qj~-YZWr{InlFhqZ@T#q{jkiyPMSO+CK44`!6wBK;E2@1rp^lK1QY=zi_}7W6C7gOm;tdI<Cz8oza-lK2n9>Tq1;l2coo9*ZwUl;6Ypj#}0kPTsE{U>%|H43c<$0{!v&`Q-UH2J5I+6VV&LfOgaVPL$Iy`m4O5uUKvx%=!)1acWsR`}APZ`c0jtbpqBOY8Tqxm6MKrE-#q%C#+LiKE%5k0zIu!v6ep2zvv8B_k3Eh^TLUNZtNBR!1`P305L-t^sJgK^Sod*pk=GGH`>0g+pxXS=VAS;b)cxn0O$qnT@~lgAn1Q|25axWd!*-~#g|qgOA%PZ)GE1uWkTDTi0z~ug*8I0y%%fegyyqoYZff8&tBn%H3sW4wXAP1WKB_6SE(hBC2GYO%rcB?R-pgQ^i@CSwNzrJaRAoyo0Dgcf3_{v_FeS`JRe7%=O?JBO#*1V;Z$F;o*Q8$8ETJ+{HA~=8*25%PB{V8V>qpnoWfpM>2wSq8RHhv3_3<!XkCZfYv0c&!pfwUOcc#n4y<e~AEMtUgWg8R$f#J{S3THc``$SX)>Ol(zVbL?)=XG4=uG2W%5R$64dtznyZ&s$={uu5eecw0mV71f8^Tb}*I~K;?Pk9rK<8rK{{dA|rv?')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_swap_numbers(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
