
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import volume_cylinder as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${@s3sj707#=fSbdwsbyK0J^ktB39wKMbgH%${YCAU*rmK?uJnoO>dNLkaxtrSJ}gs4trw~bu0LSZXKEV>b6CU>crne5-D@B7R@JLk+l?|;5`-s|(c-}^X%Mx${UkLl!((zN$sNInSD^yyJ9$p<h||B(UtkTH6X7P!yh#H^5lBU$esWOR5G2aX8xYq#(>Yn&9eZhTvxh!dQHb7{?<3K6P8e!2xj*1_J7Ax0eU&akMqnS$x4v<Ofqwz|g#7|<g;z3+#l<T~iaLC2x+k+VyfQ130$tI`+H1{0Ik@?@?Ms0<PN$9kMIMY3s#|Iy;2;(=~9Edr(4e{aois=|EjshL1;n=)-R4!G6}s8pt!dF;N;z+hS(toVACnHXAW+1LKFBHI{Kn)JSXrLl@1+>C_BJsrY^cZn|$Cr7#OE=aWII8YhGm$;>Fe<P4t_P&+IT4xN45d3dNNudu9NDLdp0y(_l8ZTHBdlj+EWg-S^v2rLwr=kG~R^L|?-~(8B{@Pzt9~A+u9Q%p>tGsz25=*&HlAo127{=nR&5_}bhKR}^`{t*0N6f$|3B%UW_{q1}&PQ-0mj07|q2$$zNcPJbU!d|dRLZ}m9f-rYj~GXWL_Ays!!6vqXJ;l0E&knIkp&fB&2VbzfUwzT-0=>EtB4v4Q1R?oQ5Y&0!dL)ZK=uL0uFN#^mcXR%)0GB;7n4x}fz^<NJ6J}G^k&pox|yB490_NZkV;Vh56@=#a4j(6MApbmK^<2Q&6ne?1}-bDaKfC`cyW1>Ob-}9xR%S(?OL~rgjAKn#o3E4s7RHt`Y*Mt*}g&w@}U)}Q*Ct`GguFHLCa6gJ$qtg*<?L<sfa9C7_T68nTCqJ(gJ^|VxOMtT^@lp0GA4~G?m`40U*k@8|Gsr?9T$?{ME}faybsIM6XY(Sv#4Dz<bWfmxrp{B6Y_OSvsIwWaz45NZ07j6u?HZ6A#<2?5K<8>8E_3%Be%eLmi9gP$i)yK!>pMsY|~ntZUv~dYJQ90rZ%#TiZ6J4slfGwet5#)m8{eQV+{xZ9JbtE1lOgnl=?Wz}l`iSH{jmh6f-C+tV@2cnt|Zm6&yPz#?l%l26P`(@>@jQkRUL>5WWI40Hs*22`ddn%&H8S`Ah5TuV#lDaa^+aQZ-I>di5=zSPpa&E0<?JzzLaJT4tK{(P|mj3xMqoor$t9m%N6db!1|y+WALSSR<7HDx3i04?Y9UAeKofqF)etI}rYr_OCSG0?K<ubh(yaVi5|-<`B%CZQrBb?4=ok`WVxRKmtoY-k=`WlHkslObn+euy3(0T912R!U5(Z@{|T>wc-8J%WTR2&#sa&(Uld4Z}@2>haDbdmGZ}o>Zl>@@j=IwbMY?Gq0?0-Ky&_BTx?63)U*HV*@aP(|M+1JLady5r{?cyrfEE;Oqlb(#soz#MuUzjM@9fZ#|L6j3zKDZh_GC>~LE!e;QOluI_IH37%Cn_MCXSkjiIZ<<Z%b3kH7{>7iNnAPKK&yH-HF`-LmM*JXrJYXWAAN_^M_U+qV|zF}n-*?y5%=GWm=vI0l3jJM4x&8|W!oWR16){yL|@)?DW!f*CLMvce3%@<aQU}gEak9H)gJ|axKrY)*yyXp*MQQ8a(S{rAAATB&GruJxQsE}HhN8#+IpfhR#kreiitRlq_qdEdX*>!(vXY46}j(QrBo$F8bvddGobIFq~0rB2#iQ)(!Sxf+KK|cqKD1K;pkBd{=2!vO*9I0?z5VUe=^wC^i8c7gP=4G2>Hm<+Sg9Ir$@ePzfFltg+wO=ZS=m+Dc4^re(r?JS6PO9SRxvrjOjAxsET!$0tvy0ulk6hE!Y0ySTMcr}P=V{Q2hf_%BhbALrzm1Cfk~OJ_12Y0(1H!0?KUd@!`Rf5@E-$^Uh-rcmTeHJ&1tlW;!h^4IeXRikO?LwVSEte5mZk}X<b=xHutVD;MsC;hCj7pPI`?09N|m$=2&dYW+-Y(<m=TzkKxl{>-ojdkOiO?|0EQ2$3m@Lx_SLgI0-<lIN7kE#Kd9TKel!dUlWM<Q@{9MtsBHu@cg^4G&R1z-=m^{|?svAQxv9xrw8`a8Xf8hjs?0brcx~~pO~^%4Kwr;TUU&}K7y2(fcyBeD8_--vKrry$XV3<<jzMm;w3AZy^dTuQqtk5R#`e4(gh!9P?ZXeOy#lS|H)w6YuZw24{QJ6W$uL4!a}rX=38MYJu|0yi>L~ZQ>jojTcTkt)FC82%q=pNGRWasue)}_^qyEVaQIV5i`#LTF*F*b)xS8y3PM4QL&Gj|c&gSEye*xw77TE')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_volume_cylinder(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0.0001 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
