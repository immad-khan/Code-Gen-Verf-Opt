
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import count_element_in_list as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02!$!^;)5Y=KkbsD3IQ6LKn<WTg`&xq?Kj@_Pm%SROOQJ<=OLH?p48IdMALk=a9&LN5@a^4$mGsDF%|B9mcS-(_o|DH$e!QNg=_NZlY%pPZ5^1#1+X31J6zp%G)mprhHwT0W34{f;+AXA?HB_Kp%*_JDjK4%ZcaJcBQ5lE4Dt|yglQ;9K?-wg0sr?ekj3W?;5YrTH2+NLcZg@6WDbU3d?Uyj42OkT0aT)t^cyuZd8q)|;#|4R*sYtok6wtQ;KU0d!&zJ|;|pUVyzYDJEsls$syYG1R*jg-A*k2}u$oBszYqPkBq2`p8cu}!C#1j$#c8Y85E%;p{;xS}0yrHWkrZ@eylgl?f@sU%kDIwklG-05y`0J5pJi=%eJm}N2kc(rR4ubWz96bzktO|{t!MJ#c!8j$YaiILlqcbh$@`qlmDEecB9Za)05AR#SF8k!*{-o9J?j`ozlYXr5eZwj-`?Ojvt_ZS~)iBv|G=_QKTX07H#i$!|V26S>i7j1gBJNeC?@NR~Y&hSI0K{EjUylnACg*~-LvcOcT&~I7*@l4uzm>3>wC&MwRZ%!9A7$Djp7&L&qN^k>H@AqquyO}%H2}S|zF>!V_)p`w0&XDhrh4=tE_?<Y^&ZXY%P?yDn(p8)Uk4z}oFp^3(Ej(r~BE;EHXpBzpkir;^yM25iOT4gKJW?(F=8?d8;N!)fNa-Zb5Zd9fJ#r<LFe-y(029<0)lAE#-Yy=)<6a?_0+cwgQKu9vLGz49eM2xeQBa7A&9#RK2^EP4g^jUX^Tb}zQDYL+Lk<N%{9;orm+a4&xbm}>aL1!s(bNPXPJ*!i=#))@tXIG=mId++sP&}77gmb84km~NER};7<8NK~h!fb`=KY4#q<D`gQjXa$5+H)^*@NSbgc}=Utw6wZ$qVJR{gz3m2d~BK{pF~I>^%F6zpY@IQxGTH0330G-Oj(;0WB{ecdcxG-PKdE(>~>+(%bb6;ElLIGi0-}VF3UX`A_U&b7UDWiA6GSg!tW(_x*0AUV6G&IuM|qar#O1+n88HJj}u*HK%!KumC)1)%2mBlhD67th=I3wOWxEh+Zjx7@8VWDcS$X-`Lj=@_-`=sodRdD$txKcfk3F8haON)M)2p&i(laM`JQ#I<kxE(g*6_RS|3x&@7ybh_>w<wiROJrT`7zGJ-Zc`iUV6#in}L#yKw~z@3B@2>@a`mlUADZh+C}s_3;<KICNR=!p1!K*rDms&s0kx@Z#f&dR`hKjEfq0A9#4#=U>%%x&uB^2y1iRE6qA*i{~YLhLa<vFpudjW)Q*C0y4EhRS<kX|Vvj8{yUm8VL>sNP21*{S?wR_k@EEVmTlj^<UC5R{ruTfC@+bCD5$~1nuLg1vK4>FMVJFA6PeFCXNvZF}Z>d4%~3r8S|eu8sG9$60L3UzJn)5s2(1M-tU3#OdCZ~fC3G6R^V$HZWY6qM>NQjviny$l_6-}2r@#OvEI&CoeVU(on;9ZLQ``2?+X;bKqOod9f}g~7aI0G8WqxnpHB~v)s^@ZTqS71gs#URD3v@VIn9c*sY^S8;U(k1IB$u$e;7gVG7<p$osZjv-UChUcA+UioeMCcTMv=|2>r(zMzWXGNlufHn+PW$rWxS%-{HQY2M*wyW5=JUY*x0c`z!ToxAOj6<So`(0Wai|g5W<C<+SV')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_count_element_in_list(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
