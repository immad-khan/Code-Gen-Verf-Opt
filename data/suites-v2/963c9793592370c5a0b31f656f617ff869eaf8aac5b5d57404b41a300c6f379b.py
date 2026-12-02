
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import extract_string as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?R-HTgA6whupxyeR~r3GI^s6|RaDwfhJ6&FOelr316zEnY*P14<L(@pknwr=J{d{AHd@lf!gEsBUD_Nh=1L@4w{u`T+(e?k6*d9b}_=4R&1oSC^3YoWhv?wvW`=Qn4v+bfkyhs(RO*~iC~3|RH-Xt>tjU~|3h){xaZJDs%E-Rf-d+8}MVhTT?&*S7k-?P0gSF|NTj*qaI{XRwH+ai27%q%ke63fpEtP}LS>n#BtQ)s>(+7L@%jjVqJC%*Q42SgLKVwA!7Eth_T~tUTCEd8K!Gqd(vk@gjXe1>i-1y;#5;1fZO)V{@5^RaRN+u3zf0D(v4($7N;YKHHjfKe4843CpF(l|sr(_Hssar+b{vr%9yqOghhU=czQ?%3Q5B@?{dBJSxf3VEM!T_PSJ-Tv;CV*UpS&e8tXJ?48s-`NiQ4loLz9=s+%wl!7Da0f1Kl4o2ivD%Y;Q7TS}ij|S*aL>8)<+1W$GV6pjdM2z5xBXhxOSFuC7UU$2PgCU+s-$aWX0eFLOM6d$#x2VzH1UO2hU{5m)#rPQBoT$y_dgOuzDFnPtj{}?lcnjcdUobhi!yVnD<8l(<9cTM;qg=*w%7=F&>f2N}(Yru$UsIK0h9Fli-k2bT2t(e(lIq@IHdiL;$uqU$3+(#<9{?-@oWk;F&6*xR&HkCbc$$;cz!DLgR}E@oLT$#H{EK60#qPXzr(H}^0A{*Tl+QXln>)!w?^?DUFnW|8A?HX@g}soq;5j{}E<+MFO;~x*+_W_z5EpMKRzU=E9^fOA+iE*1xg;z`Fx97rW_5!ox|_a3J^}a?-~vF?SsTuSW;{zQA{(+O>LT%-6p{%*u(JeD7pg(Y9nUz!<YFWoC8nc<h>2>3FKMgLpoUN&4%YmTTy?wd<#ogyqRwEnPA}vA4VwMBP;1N)b|EB9p)phueSiVLCP0dn&I{s_g#Mh=JOtPVxB~Fm|B|xtzfKZon5u#t5F7?+63e!5gKdqaNss~?@J*7&YM2iRVVgas3Hx(WZL>QpdPM#rIx4hF{(HyK2*-|8s<LH?iJALLfUf|)o`R){+uLy8eQ|NnrVOsJvPPVnqJgdgTm!fcaKjet%s{2R>Knso9=&4<4Uw37@>35PDoW{Q*s{W+@Fb)GJMuX-e4G7-I%OWTxOWUi^WI8^k7CnD(Y?WiEHou^Th@ZA>stV~0q$VYFik|wFIK;c1Lj+R?;_g7xI~HYejoIY$M(J!_yb`sZ3dUT$&DV=Zu|)F6WK4)6>-o0nJ{*uD$ITLQXk?WI<bENxJ%?k48i$}5clKNp61nYn;bFrP~s&pFMs>lBY))^)}*=f8BWePZ#CV+n?X{@Hy*mA>!a{~6sx&sw7`!6^O+u@%D4^w8mQih1f%>44;*ftP>Is@o9!6=;RIRsyUiA?-dvFrXuv+NmFo5q$^uQs0}`KXE@9!hgfcV!y$^Ze8)qI;N)UYX978+3lm-JeMW|^<#!(ScLFniYfIqR!Mk#uh&lHH$sbC`c3*ZsJV}K_GEvv~-K9gA%*8UCfPl)=gd7GvRPb9v>*mM6jhH;B2cZGmwjDl?W')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_extract_string(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
