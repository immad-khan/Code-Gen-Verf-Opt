
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import remove_length as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Q*eTy4K7?0j-JgaSNG0It|wpflkjuRC@=^cU`DAGS<MGAt<C6n%Qo83A)x$}YuLMbAM2)-fGq9O{SAE^BV`3m{VnP)b$&%Pv^WcQ8)j;1&B%x`|r>&!g4N9{_bva#^!arx0*w`@l4Fdq0GaRSoz13`|c+hIg7(OXa=7qh1K4ZyoCa^iQ0@ZBb9GeQsijv&I8(*9v@QHj(-5i{!_n&lh&K5sB7+agWM51Ge;K<(7<rL^M-UqVTOE<NFZ_52WdDK)@+SmEk}ugHG}WAICFDSP;d<Z$=CrTEJqN{$#mA+GP;Ce&*xT6bLb83~vtnAeb2vZ;`xo}i8wkYk@WH8-c#Vq6LlmwC5^9gv{YunCoj2b?x&Q+;eH1sV6KaD0!tP8a^O1shRMI87&DfuIMj6WDEuMY%&gCunc;wK*VZjCncYX-QGFv-0VF$7?7k?bnMipO`WbHzEk3AdF_mj*x_1H&n`|M~*atR!5<=oFlf)s|w?lT#V#uv;Bk8Elp1$9%h~8z?}U>6$ZU!m30?z))n;fT5*gxML^`25XFa&Sv?qhHd#b?Ewi>jaL0!GD-v4r5PHQro;r`s95J|zjr39?o7AtF8CBOZ>1ngwlC~RAyn^>2qxMjS1n%8hLJZa5{&FY?3S7fVt_}hZ(vrW7H{NwhNc62~a=gEyX@#sdQint}bx7PS#C1p=+yguVH8IMFSgI=xwkPs)Z)Gg82?D1&5nz8o8bBw?tFas!I1Bvq`sf@2&%J^5p7lz}Hx<htin2W2D!yPbOQ-jnWv1|22_R7!SB3*?@*6lvba{vIJv_dQqLjal)p{ZO5);eaXYd^+nU9OgNjeAL!N9*y;bpbt%&(hsK-3uZ#gX3fTiRcjGW>;ZeK{`Q%$G4x+ZI+Y{{Y{aVv&ior^10)jeIX1{t)Ev<MDHHiAIhV-o(K=sUDjJ^yu!UYXF)2GLQi>)@1-<TASblY=Yd-s*WQSxq`~5)+gMDF&Du&RH%>e_|qccT@@<))<g_<CStg(t)xxyG2ZCkS$cpb>@uv1%@=3mgsRzAU)MjW%u%<ZJ_jU?G4GbnQ^`$r0qmA^0i1$BS#R>4;u!Jw^iJv-wrh<zQsfS!yHB>JSP-NvbJfc;*Ng;mZDy#LTKc5L%qbVXU~C*vS1eod$!}S%$K;0HVy?$RXQ0}!Q+Zrz1AjGK;N)H>$B{(uZmMr@yp2sWwldYJl$o!?S!e5fagKU_z)8FKQ+&Z(9dr%!MI)H2z6r4WDU0P<F&yVieM=LZ?zpNKMTmOYR6hZavHLH8mORxrJSnrsQ!lf}Q#DHKXVm9dotkoU;>85|e1Y{jA2LZi?o-3@wj>zuON_IJRdS~7Utf>6fb(Cg@dFKL-JRq?*aNBOKq_kGXFXP-hXosag{_QS0Fz%A=^50E^gb4a>1=!x?|3M3_tf~e>2NpEelYmT<vXmwUnP~j!Nlp7zsw?i)=bB_hnX+Jz+K;Cw=C;jb<g2PJhP;Thc)SEJYl{P0RR0GLkl|?u;|xHvJuu>Rpa+#V4>D}$#0oc!1|B8Vgqdc#L@IxIvZ0#7)w9sNZ-?0fl@SoQPdF(ImZnCHzozm{M27f^v_vNs<ixr1oWHiL24Z;2=HM0Pfh+0eK=dv')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_remove_length(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
