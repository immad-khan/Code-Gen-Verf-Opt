
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import lateralsuface_cylinder as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${rkc~Fx_6b~e(5Jb6;Dw2R86p>4$C51&rw1{XaM-4?#TRub_Gz^Fco~T$ArX9Sdgt1V|P;jc&Q8@<NDTno_B8X6sf(b-GL9s{?OB#rIyClmWA20LX+jsqbZ?`>x#bP<L+jW)y`goI{8OjeMT>fzV@uHM~Ahn94{D|3;stq4TIA<irf=WE;AlAjIWKc1zslP5ndb(k?mGI<5Z)Pt7J0`J~D@!fa!6v?bUG65k<OmCyzI(jx8W?B?!Ge`*VEDLT3{6W>Q|(O2BjC31QK!ul#O$x1{kufL);3X9lAWp-(`34YQs`79tpIoL493a#{*AEU(X{+Xl<42-DbgE^6JOhPDyRQ-BVwxamiCSKJOgj$fGr;-n#+kEG>-hR*<YZG$HayJs^M<N0YvU0I`jIP-WAugn7`8exc&42_i-mx4+LI&Gut*{&#!f6c3zEmPIT_xx03uXEqD|Y$nnvRUh&03BklM&`((l09XUZmxWN0OFNQ|He}))4kNVB!#yyCM<Q{QuE-<9bzyhc0N$Db_y2f=N)-m-h4gwm8mQ-ewaV$-rath!v*D4|DV6rX+vS6!eGL@mK*+Kn^!uC8yV@xxsIDk$9icYl1(xex-6re#VK9SblLN-yPIz3eoRcf9TF0_UfkJqhzg_v{){?gT-nqw2kc8geXYY&mfU-MFKNTe)mqMlMX<KXdd<D%n68fe-yX>`~#JBj08jJ-^%--HJHNr~oqtUTJxb0G>Wm3muSw!9!rDnB`P#3SBRV;>PbT#vnhKoc<)fj_ak5wm)v()gLqAZ`zo4IPYcEH~P>(3p}YnDBl>Zboy7wFOuQ;qg(~6+<TqFI1`4`<^SY;rU?o*;zO4EU;7%b4ZIB{dg$dbvjfq$TYWWc=)^et?{Aux0+|i@dk*=$-ax&_otkLO+u~(^YbFw2ov|)VO3VAUZLseog!J)<vTULK}iAH3<B>Zn)p*EtWHm#!W=+){hB?c+j}v3!pRkhC>sQh7)o_H!F~A}$E_2gwuHs^2@{F&#UFdihAB%1gp)tJt#Gt8qi_&RzB(8z+9@%kbTAH$uS`2Xf|&D{zA;%lK+Ha)(yDN8ejmb6Dj0dH*zKgJ%^(~|YvJ)_9FC}2NmVFqENhNgmlLi?)va_>Kerlbr*h%l?9WU1Y!RhxAh;>SPp_p)kv0xNDBF6tbXx@hRX`{VU3j{}U)W(tX&VUL!{!Oy^UO8&0voUHFzgL%g-E*smqm^9i7NzZ1U_tUs+w83jJRQg)t`5;4WR@8p{*o)@a$H~-Jm+*&BhlE9Z?RHwFyHp$n|SX^wOu8lntyZO4d;Z*>ZZTS#ce4b^Mxe?)`=>QlgU!JM*t@=S<){LdH)=4CD?Gj{(jH#istv<I{((;-}{A!Z_NAh5U|Qf&}raN*0Vp^0Y~)I^p5`0=pF@!T@cKK%@2LhYDV15<7an-ha`<u8$FpCTZB<Er?}NAOpgPcXrY4P&*0%KnT3{U{2tz8I(X*L<841I4e(Sh<fjVtJr|DkRV;HTOUpV8hs?SO?l-lCrH5RkZsBwMOe5Y`y*$EsSAZlcJa~_i9jj%uRBv*b@>Tpz3iz=eE!y_McMqQbzWJ%3Ty(-z_#e5;gl>-L&|yq!MEu8MBIMju>{aSPSz|YQdyB*wK)3o`yJQ>b`zlT=ECJ2Mm?64w*-))iu+GnSLhq<U5=jwXQ~d`hd2>8ArwL|#AWQIlYnwrifS`mF4Z<GkE>}P+m<tm1641uX_YwKLzw6N6BlMVOXQSX;5f}EFfJN^S#N9Rj)JYQiMnHbQ@_G;P3nIs)u$j1XlSoUFYh_ar9gYd&I2x@&_N{cv@Cy~UpY4*=zjxuzb6')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_lateralsuface_cylinder(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0.0001 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
