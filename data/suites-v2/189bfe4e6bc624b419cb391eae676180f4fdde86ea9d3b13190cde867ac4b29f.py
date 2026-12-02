
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_samepatterns as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}>nNsikvEQ{kLbLlJQ(2w{9x%Ffx#$199V4#@RPtAO$vSe8zMN*WLi=BvzB<`fY|86#$pZo8fdHvd($G9K*+j#gG`u_L)vg?m+``C8F^z+iN1hsuRieW;r1oqM7sdj)$AgH?gpB`=U*j}lFEsqF&c~AtFcYO2c9!Ee^k;ihIRVg9bv4Tf*wC-XRJn14rVQV0mDkWu)j)a7^CM1POnT^#lgO)~}9Nv86wS~55AjU?csrp}kzkhzQ@@iHxShO7&)QrF*(bo(UN{lsqo>U{RVp?)c>eeYo;AbUF4*)psuGfGs0;Ra6R^&lCB(LV<bX)%qawEkodm|+b!fRycMSF^!1-IsBxluzQ&0IwF9yM0zm?LHHuSVNM`bezsU^vo-okz>(7?Gg4H2z%_o_H{16XnC%B#}wKr+$z0n=uEq@yg%}R5<Vte>L~#H1zXd<ITaU%1Dsf>}|(t2twu71L1a3n|l`JGiR5a@72py3>Gaea|b6(XOQ`TAX;%ABbyNpeQbbHrcvS+-@amR54{}4y7AP_tfQEy#8Z1G3_?+CBlMz;^fqrn`aP6Xxwlr%aGT`^(!!zZA&<1ERpJH4r$uzO#Fv7(+o6;|ttGa=aN=%Ts@tGj0iy-S6opZ)d*WiiiZV$oJ{lsTQeO4e-OaLtEgn`*LTNb;oc`pKtiI@wv6c{3E~gKl2|yA^B&R`yS<xhG_Y$;>+?T5xcfofCasipLmxU9|EQ`pXcsR<eXLGwLTA=oTu7Qdv@TsX7Er5vPW!!aLRM0c)7b5P9Rk^kaIu}MDkG7gHZ2czs-~#XtNWfme0{WJd{Dd&q?~}PXp~_%|ethK3gl=IBL^J_x{<WK=<sI-T7EGlXaL5n^I3V&$qEO-;Qi+VhVr*$$|6woF<!3bw5!a<o49al@4LY`4v`2w)4TSO>R=$SCWw8>E@Q-=a(6+)HA_h{X;9~|`8R=0e_GJ8tO;?YKQX!FtSU@&!&$Xo{a}%gY=Zb6}X<mz+_2VG5>Xvh33KwmVp39e?<B!g_xp8p>uJ$~OHRHi7mSPge0gw&Np^X}FWD!sW%VtX^*RCO2+pmPwwzMH@r>qMrTTpSaAJmv2nZ>P0KJC^CA7S`blH#Z@7_+VwV^b9Fs-f?wK`j{@MP#ZgqUIrU&H`;s(iN2vBF``>hbhNp@T$J<X#Rb!YV05-41Sc;uB;uCp;tnqKzU}`;42ow7(=K7DVbiTiacuc2-0T`i!8xlZ<%C@v>H<pFl{asV)EZm-R#RC-{@qNfj`-Lf#nylP^;Di?inSWD%mv{=mxGHOLfF)`88}%Xi4i5bFrncvr!h5Bi_57A(m=yth2Mf1Y3e<DDrJ%`iX~xOWzy%D0SpNWGBfb$PuL7upGSU30n9S#WmXM$#vK_|FFoK4~}fElOM-nGOf~m8YZocr`C(gcZfDIPnk`PNp+;}sUgVFY*~Huk1WEa`47RpN<0')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_samepatterns(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
