
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import surfacearea_cylinder as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${@sYe<t}6kdKhKUYKQM-&C3?1#GQhehjReO)z43_~ePx~R3XNSldSUbdXeOq=~M3QEePjFQ5NDAA%H)}o9gU11lCp;?hc7YHl!d$+yk>+$o?+2G+h=Q+<g@7a2GXf&EAp(kMEV?ZZ|ppjsH;koPR%&T4!=Z6AEf<=&_mgdK83*vTj$RZOg@;7t-#g>7VKl#KOCqtqPO_{kOWhgv~AV$>@lt2k}oYfgVyR_)#GGYmw758ztuE)8KSbBf(DNF}Qk#H@D*OT~d1c|(smlXq$p2W|Ggh2%D1Qvrf%}b3skS&2i2Ayn8984_P0trQ8Z3d%)#_mfYJ_A^KO1Op~f!B&>_L_kukWs0?V$j0nU1?SIc>pPD<$yx<jS_fYHwUF#p38f|LqTmfydDawEz{bpJs$0eF5X2OrR6MZQs1ocp9+a(@CTp5B7j7iS1v#b=PjU+C7j@x8hT|8E}MbuT}cXqITX78LsR4%8?lVsUT<Fq0g{8+5o6ySxVQ|QH>eK9z*#>hUr)+DR{{wIYS{`9o7WO;#@6?-$P(3#gLf!Q#=R5Szh|Gy2RDqW$HB<$&7A&idtU2)GD_sN)aRuq=TU}{PD%kmCV%kBI07;l^!Ia^vG<G}Sc-&)K}L{jEm`+Ki0Z49c+0(aW@N6)EdxlTmtupyB-P!}ap%2#r9nd0S6}h%>^j{s=u2^J4grhpMiv`N1wcj`N)_xOgEViyxYFbILM_E}C<lo3^)aU+WZI2Ncwf@kCx!L(cv0=rGDjgK)RFV00I|LrvI^#$-erdsHBqfZ7^Qk&$$Ss1Uqt+w821n$Ihg0__lX_Xx}h%y)mdNute<ieJd{Y`K5$;K^W^|Bd!7AnC%J8v0I`IV5-v;*c<QA0HG|7A+_FXl6uV)uCDlDNaHB@ujSc=_K5J>L4ZH6Kh$+mCEg!NDKZ5Nw(Y!VTi>;{ln7hDURx8Kew=wNI+ROgH{9s3K&;QUsv<%gtQLI*$3^fj|zv?l$p%#;&c@W$X`9v}0EWT{b_7K;lrgk_flIqTjyjEhznOD!>=fb?0_^`@^cg?OEFe+JfC_2s>^;>D+EZ6GxdhP4eAf7=TpPtQZ>+b>?tmS#h+Lq8?4tPX*dJZ-)icQ&b{@K^m9>u)47T=Ve;5_rNW=niVZ8zG>Sl&ZKP)bTa{}1{P6<E8n')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_surfacearea_cylinder(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0.0001 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
