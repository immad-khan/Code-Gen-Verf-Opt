
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import unique_product as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?RdrTZf7~j3y<6b-t1gck{c%`5fS_-v*z2okXcQKYoXo0rSLMvx^9Bm4ef*eWvkG5(0hlxoOABl;<w4ugFG^u)tsfkGwjV2~djZ{)%X$=0MiNvJp&Fr$XGo6{;yDNVTbG!3>`@O&4H@61`L3rAHTa5kdvBj1Z2UxPfQUI2xV#^6L*j0eV3w~N+OGxOrzqN6lQUdS5Zp8!^aQ=iH>{4QjdJ6nlv4RDD2_6vEkIG9Xc|H`V%Me15vjsvZ`c0X#6YRd&i#=_^5MTuUsy9sUa=FX%-=8uedMGC%AV@8cFz{k?`Q7~<;-f4gxMNXTbt$>zvQ;URJZTMllSdBBC)*W~|7VNs=5R*f*^pf}wQH$wqp8!~8tS&s=lx*9MWJ~M?qp43Z--K3Hs1b>JDGnu-DZ`66EJ{Zr%41EP{cAW8{bUeSz=b!4Gf!V8Jbao;01gOJ!MtQvm<AA(`44MSLP4t=YvS*gZFarfo7?=wGhh(dmP?2WL8?P7z;dFumn{Lp<v-yBMlE1LJSl$Noi<fd43Mp6-JL7*@4mauDb`Xwl>&QF6oa#RN0=1CZULz6K<TOP%2SSjdVz_sM@=jdvwdIQ&+Qb0l2jAC!2v?pTR8lLeV7}sBzTftQJ>qEgP}(Q&*&9z9LUXk7@Zxb<XQ9Tpnmqzizl<E~?KHESBru=(cxKmz#41tXFCz(oL0&M;1KEMLb^Xxb+h8z|Y6i4rz|VYm0u(g-4Own8Bz-Q25H}m5Hj{8?Ct$5=|K-NDvnUNy7|lzFE;To>?t;auaw)>8pFsW=HB8j(Q{tu!sW&F|iX=(+r8)TiyA1o)|QfVOxn5sbM&i9WPp5HU44CqC*@z)1N^@knzJ2Bn8FVn)K3?k7)SYC-ZjvnN5}tg3G@)ABUB!P~^}p*TG$uwq8G`kWnkEhEv!DHf43a>)z*^%IZ1r7~y4D$Y@@cL*r85;>ohf6e2TW4d!E!^*SgVb~w(JdVC8dB~2e2fB>3ussjON)}R!3bc9{zo$<CExvoH_vZ8@e`$+oc+R2|L&iT)emx}s5nW$vkS;l6}TDm4Pt0qI30{XeHyW%$|Rsx8l;A`+`r01*Q<{>O3XpUet4gG<H>4sU=!9f&YQK9Mh{_(drpQ`w$sK5IoN#E`oECh7oVj-h-TURLqz6&N0?nss(MIdI0h2d^s6!5E@QMjba5{C0Lms~UMCr&=!vXFKs^@aXlb3_CqQWMW7ZS`O#6?3LaEVJ}SXnnw=B0wDv%TD?1%+0O_hc)E_(#e5Kf<_Ex)QOr3zx}=1^3(NO+B3f#vkJH$XhXFhb1Hj4aw^`oZ1}l!Y2@n`_prI>e%sVGGm-ss+#ZKQ2%1r58mV<R{*isNs;MDo=2qU7fi<5*v~CsvVWJR8?M+0DgGMj3G(M0%nC;ZgX2iUaELwELlUPVR16HP$v$(GS2vC#IZ3w|53HU+4Gg|j&CJVn9B9KRpctZGsFVgh=_Q6!vtbi0^4z7VuM*p@??7TPK>0qIAjYde1YXb%Q?(O|<@GaV$BXZ{){(y?qM`e_9MFF3!2XLRMaMiZ<%!8WIX_3~-^})B+#S8=<7c$Ttepn4fr_m8#)rTkC(b5^OO8V253$M~~&G>Wbkpu>PeHfoGmPc%Y1k}1#f3fgQUuDY;&%@VFOuO=8gAd-5!WqmvQ)VewOcj2k{<^eh+U&0N%rvE0Sxuf+LjBmBtepy@<%_$Ehh1Hln#W#xoYv$aJJkQUwOP|i<@OWsH;&p`Y)9%|KDG0;y0u=cAH!*24hu)<j%dgE<MSPuJ0v_B3|vtVEhUKoS;9G?2!>#xa5?XA5!V&m@zKZ(X_VhA&Q$TQYqjQB<&RU(g}=~(IO0Ntz(Ob-HR3HiTT)xO`xlotjjJxLZXpPyaavUH4qOg-=uTrHG$fjmxeMu^dq3^lX!NQX?0$c!wEquc0Wm)')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_unique_product(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
