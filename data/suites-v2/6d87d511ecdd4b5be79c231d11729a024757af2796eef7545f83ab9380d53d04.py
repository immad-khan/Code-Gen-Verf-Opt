
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import last_Digit_Factorial as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~YP!@$6x$$Xm;NWEkM5=Bfv!VM-O3L+SgMdUzgSdm1)oR^HqYEsbEWWHcV6G>+P0~QBV(KImNLld1~dxn!+*c??f^A(1fQhZswezv@*>WVmF1YGA!be)-RFht&Bn9lw*gX8{JRy4O=_bHj2d7m9s)D6YH=M6d^Tl7+X+80S7>wL0$^MYqz1kuc!{#r&qc^e0ss8&#IE326(nrPGO(B;Xp0%)Q~0@YqJ|K>syz3+N)qn|sP>tCj#$5eXLC&q*CUh<>q?s?h9ZZO9cEe2j=gpq{K1WxCh+-SOemG8N2h~h*QeQqeXW&3QdkM>2H$ZD^>ELvnZLm15jpET=<g<WVdo1PVIbNM0{y8n|!Ci`iuXGRmfx0q+jvqtpLei*sf<6a!Pxt2TyieL6hql$)vz~w(TZoV$+Cx)i$_R*g+b{M1i@+Bxc6`3Nd^Sb@W+1nV+B`-}dVnR^h%Y3C^w3vAQ^xQ)GC&$0o7g-~#<+gkJqgxow?(|50g-hGc3!#Y`n#H~^&=f}#Rdmh%8xSUfCOT#5g*jJdqNn+0_U{FXZ0J5n!|;KPf|#_tBU);BnT(-MIi~h>)m}97p3hnJ{OGI9Z}vr=$Z9v$&u;RWjqay=pHx3<O!h)EL1fqUc@qs^+ZXvFt39Kf=aBaaJ=N%oJdO}hLC<$9wRap})qx%=56+ZcFjYfO<?&im4A>IUQ`mxlG{v8h=;?WaQKS8nHuP}aW%K0CCNZ>_dA?_HXqJWT1N)+IWVH^{&pxpU4Ma1c{!6UIL?(2X$t_;aB=u7UO>~W0oyWze=q}4LoKV>F0Ij5XUZonQdA8?=eNh~;T9XVm3-$%*W%!c$Gi_@l(9>;uY=7#tlDGCnNyutH=v^p!d@mBs1koVgUV{{Lzn#q#TC*qxJ&xl%D_cu<151%~WKqGRA48`;0=hR7*#zw#{_TGm(Q^CqyjWA;A0|MxIml|?%{kC+xedL<ElA#fC&~m}bi%{tU3bo-r=2-^jq_)lp{Jc?M>TqH%wt0nb&8!ISe1<C<ILyi<?HhePLHSjsk&lcREn&dOWslGyPy=BncQ1cSwB8N&*wKpkLLOOMl0LWc^=KzXR$@EcV}D{>)!j&8BH{B^3B^EQRwMLTl&S!Ss&11CtWP1?w!vQ3G`5W>L5E!l@VPn!^ZdkC-jh6-gY=iqZPe2dvHnW!5%NPJpBB(_hoKX*8lcJ&B$sGZ4)>gs{>1=0BTGqJ^')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_last_Digit_Factorial(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
