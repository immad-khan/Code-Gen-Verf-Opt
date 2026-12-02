
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import get_equal as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~djxo*@z81}W^%^q0^MIi|l<w_tW0R$yN(Uxg&heV6gx<TY2cnTUyUI6hN<N=Vy8$c1}@Oozc`RDf1I3w@O=l{MYcb~E>+mv@X`SY$|>uy2*bjS4Zn7?>J*DvYg4S6(Mu%E6wy6#H)qUtKTp3p~4A5-$!s)vg9fc$Cad`&;tE){5oREk|}&sVyc?rT>HWQA>RA8_ztKiP3e*K11COaY*@ZgK`dP7Dy_#BiFO-Bj#!dqg4V?v8OVX&Lu)Z%6lbbZ@uTY4rI--l_+=Od)eijw6nhg0l8lV~z_WkVA&kKGY=zMJ-F2e@PNGgCaY;!E(-ADTrb?<b_HUc|pbAp3ujsE^OJxN+C6F3l$)c!IEthSilDGP1b_cLc+{3rgcqlxm7?NIOo7PCYW((CeQUy2^5S?O>l+5+zNr&*!@s9F=(oq*j<PQr{)}%fJ0B_G;_-t91ykdX}90oc!(ug`VrV$58-zI3Gk`*j6NQLb2$1OQ<gOh18!?n+ure@_d1{0knA!90eOoBjb8Vq^s)IMmr#Fqhasmw;3>4;k+joSXo_Ixw)XtJ%MD9K;^NShqXR)L(xg~OHenL0>ZC_rf^{p!;;8|-Y>J}iN=Od(2MrMy29$T4!3M@$E%eq9L{8^RCu+fYha0`>$07Jwl^+wK<wLFz=uv0v$VCj>B)Nq}2f&jD-|$XaVL?icv5cNVr$MWM<@AD>9%41gB;iWaY#`_Ol_Xo?rv@YMRTY<;OTI?D*|U9+EXgN`gJ_ROKqPU97Xjs9d^zOpU`RNPjGnzH7+Er%kyWRoMOs6S&3#7>EWQ~bgqh1;cO1);>y`akoTZzdLSc=Pi*^<^{OGU%y{eWPGI{M;N2C?k@{ev6t<5%(VhlsYqIH{N6y9Nx$LtrquZ<JsEqhH(2;e$O7QMKA!~k5w<|~%O9UYG>ikJ=T=SqhW-uWm;IEw0ZBYg%!*E*b3eArZ5NzjhMX{?EXjHfCgB$#UElpI~nLR1U62r*hSMZgdexPlqaG-EXNv&)@ATm}79l8D0>=O}dn&Mybr6ywtdcY-p#Qa3ffmTJN$P|o-vFevI%sI@feZvs-1;?%}TN>aqPVIi;hnP2^>u0C9UbWfGAwn81tSjq%6G)83*LvuEPB(E?f8t*>L1*|9H!C>19|4-O5zrg~`wp?(qrSWT8EO+!dcF}t_LXHj|gx8*N)BS+=P21ssXzmS=*riS`_K-<Oo<U;8yH@y{>$knvxL(meBA~-)5+BAr<F^(Da?F!u!^#cQ*rmT6ImSHhCb@wM7pCo<ziYlmNZpk_rV)#((nE(zC)itD+nO|xdr)MqB>IV>y&->i-rLko(`=i@GxcF(wUH~xkP*rXT6A)Vt#!oY!A7imM)+la{47I!)HL-Dh`=L_2`VXso(>2#JaD3%O1XvG9Q?g4pT0Q1`Eq}MPgc(^7(2Jc<#Wd2ZE<nQNI&OZ(RAO*#$TU*zkc=Y{o5bc*W2D(k}vXl`;u!rbRHZrI8IWDGk;f^XYC<KJp?}rumx(0J-Rl2`+p?@w%hMY*5b8jF)CkLIlF~fmhGdx)x5;`?-|N}XCY>V<*pURNy=p;LR*394CJUf!=f*Ga)VrB24#_d?$Kwn')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_get_equal(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
