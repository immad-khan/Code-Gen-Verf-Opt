
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import check_greater as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~#qO=uHA6i$;((xhptBH~4Q5)mvE8>LDr#Y%+YrMd{kiw9xd9=GbDf+7lnC&{e`QA95y6~zk0OF%DzV6Ua1*n_2dtF4Ncx-;p{c7AqtCi`Z+Op@I<^WMCl@BL(HGLy+1%q?a8j|+K!S?xdz`nj4zi-i{S!b3~FzMa-X6rL5l^a_X;FP;8k6I%SJgq9+qML#`6=3!o4)P@XtRHh!~15y!Fuan#E{@UE!3?Cr^XRp0@<NNwh(-|6Hn7j3~HsU<mclN;V+oL1Sr5E0O->%`Nb9rU$*~`1NrqkD$d9_hH-*o=Wo$hHA&xJHzFQo~5G&v~Y(Ovw}ggW8Toz&4~N+FAbvnzu?k0j+mo-isZVe{1MHd?S{4BfH9v$e%+<^EKm{0UUV5+!0$AV!XsCC3Y7*mzci7Hv+8rS^UQ+GOvK_r;^}@r6PnBueYns)pfp6*8-?Jv_F25;}4VQqQ$`IP5a&Euom!e=%DQ9M+Vt2#O1N?jCj&WR|q~l2^)JmLRfuV@0Gl)fmg`?y`8utWb`zb4T}?kA1#~X+?v+s}RZJELBM-(87qztFR{;hGx&if<CyBS6VPb>%2Q<of8&}^08Z0zRp&!PeWHGxbQ#ZFYX6l;W#Jb@RjNxJg#KP#hls$8bKK=!$gwr6O{b=*e<zHu$`%k%K$c02Kh|jIJWW~iD*et(L63h0R&YvGxb<cjA#$uUj3Z&hT&x-yBJ|RsB}yBNba&9?kxyF&)nz!x7GdV+XjULMJhHRn%}hYS_H(%8^i(!M?tm5H%Vm^utBynS~DEmSqThlG1KBoXQtGXFG&Z2<hyXwo`2n#*v7Rz^eXVaPYxo&LMfJ13=tZJNU!?sR7#~B16&b(Dmc3EzJtI*FjE1YCkmQ6t$5YX_hhCU)70Uml;P%VP}Qugtb!WM$jU0B)G_z*lfUmyC7wN)tNgV_qqNCdL;9^Tg(&fnBFM(u)r-LPh8O}EB}z&?Q9(BS?s~$um-mDIwdw3dtp><&CBqk0X(S<jfEfBLqxHD^6KNqj!HD|<!AVq6W2SFXZbh&QAl=)7thkjh*;fqA(7k5beIV|aK-zhNQgM05qVYPaNiiI}0;G_r9kf-8o6GDzexi0~T=Qm(A<Hp_Y^&-I2Q-2@4SYaCy94N-7na2M3473?JyV~q+#iVSK_fhkb5Nx;q12*`-K&24GSJ^N7)%wOtFfLwbV6FOpz{}%(YD|p6R2iDZ;q>l7eN)p;03nXo5R^rcV=Rn(j?;o-a;xt-OAqo08VPI$^')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_check_greater(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
