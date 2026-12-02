
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import largest_subset as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02zNmCO+6h;GznFMi7AWDQlNd!d;MclV4EUmIUc+v9Wa>_vuee+*<@z?PS=3hA9qvkbldP(<W87?0a()0RzdoMZsH8V5QuN|Js{(L=?L5ioe2B42kzy-iXz-$Hw`S>~frw+iAqL<DCF6SQ)j*C`j0jKlt6l5uSlfIolKAxnm0UiRr0R95f3<iI)F@qnOq`_e(Y49w2f6&feNlzOx62Mi!DqtHkkvgvd9{`^LKLNk(JkI6+P8$HIkuI_tEquhcDq)3$?$`03D?DBgB?I&T8vqbg^<1P{%cZ3Yc*4|bovlSAF5!thMB>|cB0BW61Xu=i0M`KElCBtPHYCM_iM6DUHUYN)cOj??*vP%g(w0g|Q@eos5ZMQ80d@cn08aqV0B-<q0q+1G0iW<LMd){fPMhhhl%k{d0Ek1i4|oK43;-wf6aZrC1>j}QM7_%AWhPCYl{mpSYKfl^mI|&?aFx2wjJxuU-f@u~R&KYv!Gkq?4!9Sjs}6z*TRjP)L!%bi%ruJ92erysQ0Su+w8DD%vzfGUrL?*Uu%z^nIVev0>~*pZ(m_%Ax(&Dk*x`xp<y-=*&WWJdloaDb<d)&)tKO*dOS8pVY?z&pbX+%xEe^M}cJ8``SX)}XXUvdrG|h7$t@6-yp1RKQ=jfMprs}s`!DvSBk4yJf-6}&@YiFTuaJY31T^i9mxa`oAl-6R)Of9;7ey*{f3odT4i|5&IbNNS?Hk;E@Nob>;-1j=U(2a##mRXUK`QCGBW6O7!N)|8evkS^+BNb_m;IzjRhlVk=P>;y?q&Uh9vy~KrvgVCUTX-fj!HvGE2HMZLjBT|Y7kxtm4+<X@(~`YFD3|agPQ7ZZoUbA1O+ZO2jgp>%Nx}mxDG;*~4Y187$6P@hA!tF`CO~A^VywY#kM9&cBNPfOodnk+SuQZk&{!=5>?)5F_2V3KqnwRxDi?;U8^2)d8PkMr6Dlllg%%xP$c~}r$VIY{{`3@@{+y_RsjF>hOWmqhgf9$jbO!mGZ$JkY=Zj6AJ*H9~4Z$0ZrAM(lEivg*EowZ8`i0%1v(?;5=mp(uG-)9%ba6B8w5M+)a^F^*H@pfvi?awV|C!+A^5$_qud7WsHz1BSVKa~}^|nSUBSPuzoakQNzyN7h6eYr&yb2xS%?a!u3xPDXP3*qGWS(aY2&9S+t<v}GO|6%CXl2`+?|Aj{C5WyO@x_B}GO^Q(vt^<W$`#w$Dw`^*JqYD&5pi*%5fON+Fv>P=y!+hHl?1Ovhp#03HMi2Mg-wHOlX;G^-V;$bwJRfAm_0E(e2wW;f0oboly!|p6&A-Mu8?(X25z}h(#tHodXHnXoZo2Tzyv=j82xOISJZOpQ0`ukzLn83k^8psZlrH`Dcb7Gb|BC3)R(5gSf8v{b&34QaJ0WlO>XNj%Ws&6Y|itwfW#06kJ%TcW7IIo$qw)IQ$NwJvq^2+G@=u>3LW{EAIrH9D?h%w!w_*lQNa#r*YKwQM+d}Y(ZwWT5YF{);fJ2|Ch~P#MEtYJFb_FxyMg#6sd*M~GJe#MelvX8;Q9SG^v;A5OMy`H>FT=SvZ3$%Iv_l{hK#85>$b)EvLvQ^Z2i#NW%Dqy<l4@>e{$Yc7xv#_ch$B`+H=K2ht1t#sBllR<*>diHMT>Z4(nRzMdQ5&3FxeI980z^B5nQycg9=!')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_largest_subset(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
