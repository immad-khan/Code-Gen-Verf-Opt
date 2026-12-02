
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import find_star_num as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$`g?TS${(7{{GD^OUEUc_=8Vi%~PDE>C%Oy6L7<lPFJZF3rt(m`<HX3M7q$pdt(mgbbv-=%R}V3Lzn(i=?~|vFKp+RjVw#FbMMb;`#Q!c?ZAeeg6OF@P1ph`S|!K{Z?h$KY||}hqjL*CjNBjk;v(A18K?45BF)M)bo|{-j@oAf6)j2=W8R$?HvIU?+bn}ZzbXTmD#$p86)0E4l7Nh-f)3ZHuIT1%5LCa*<rco4?28fzT%kg0G`D<i?T;fug(cUhW&UrTd<CGLiTs&^4fAI@I0x1M^_(IcbxfFlc5uMzSL#lJ2&t`sk-dPgTM=<?hlv-fV+8)6{d^TO*qFNT&b!mx(g~5m~R9++JI}NN>3db28Vuj_-lM&X$A+OfWkA)Ftq```=B(o;~ZAg!;$MJ@2MIw(#w&()tebs)HhOCIS%j6KxA?hNGTD;1t4Wa7A`|oncSJi@VedGnV=EXa^Yr?bklWn1a6j4aBA3l(-}ZSJpjHbVzt?z=Hkv`PdDzfV9&+uGZYadd*z*VH)qV&#_cj=MuwE3?r4L`j*0yjfa_1*ueoFm_AclsxYP?bKl9DVs5=gL37?o}#lL9<p3XHaMf*CShGGg1b%XK-D@^Cz?uHr)DY$5ZsU;C{qyxz(GGPUhDo$Su`X5=}bub1h6q3c=XF_ff5ltuLcJYk04NLMfIOBCzeW<FigKC<%YaOUY5-|q=Q4`sp3O+h%T8DdmVaFfXB`Ech4P4U2{gi-$o)y%^>wcgx$Q`)#mZ28xAWg~`ylRIH#fVD@1?>{PIc2GmgLWx%#qfLpa0Bzn*u+3D7a}M)Er&^DiW4^h$q?U%5y);LYavjNk@c0DTS1^-N5S!DkQ+|K;}0a7$Z{}{dU2i4fg}=nn*xr%cn_X5y9@RZCjJ?Mev6am?J<w_)#E=@gIM|!_>_z9`3jI)@zZ$<dPA(IFTNXWN4+Qtt9C%PmdKU^vdef<3#QNzm{bA<M-$=ZZ|+c=nA8K`aVPsvTXXDn=wCzO%_rcmBGQroB$h~I82Gfap2{|7szE&kg;#<gdnb`uKOjem%q0PdC*q0#ViLcuYv5VVQ*gBQhr$%%=*ZfBBSrrJ{M_p>')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_find_star_num(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
