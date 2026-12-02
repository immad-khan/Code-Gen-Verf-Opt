
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import check_tuplex as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02zPm3Ej6rZtYY;O;3Nl5zVS_mXP)IH=F*gz`C9s-4d29}o0Zk^dc*9%HZz$Orqe1RN$?4_k2p(%y-6XX~eUve`;+kAixVKdTXG}7#o=Sd@v<HOh<={-qLzxP*KOg+!L*kAP6*L$gdFYD*OQlF;&B=zs6{!!}xL<9bApN9E2{}T~GL)jPYmn}t~0ecMDV<Z~3%GT7sOxn=%&SD0?dl`FKaSRs465`a~<3z8HgK2y?nFTvX2h-zzoJ_J$^4H^N>9NoDSKFL|o?(x(<xo+LVXgTUJ(oWVp7cC>`;p31*I_kV{%%&xm(7$DRZLU=d$CaZe*QQfPJWmiPNqLr>+e;3cY6wR`dK*wmm_aY{oARZr2av{^CEj(0_2&`W^X^6Gcxu!^VvgeohxbZQRo-tD0IvoUsj_Sum%^<g0;kOV9HSDSiOcP&bMne+F=k-hjod=SvZZSImW`BsX9m>wKjN6Cz~AcuDlP_tm^D8f?rZnw3Xx{I8DU=y4)gT+(NvM!zqK0v8II9Bhp(i+MNst$xPi91P<mh8vql=O0CgpYyIZ-oKND;KPM+A+1CublBgnk(Cz}1a}6aR8aJ>Y)to}?mNoK(l$&H1^6!jw%a|m&2)In?Jtk9GsH!<>yTk_I^BtIl2NrtXWECGi|L@wP`9`cF+svpX!rB_-SrD_;3eq(R7insu-Ie@+^<%tl!z|Y~xgp6lCf6Du*6a*2<rbI*DsptvI+S`FoNJ*bfKqv>2j5)zzxQOP=B~tYgtU{gqgFY(g)k{l62$u&n4I2_&|aqXB#0+;oj5IMN)g^aK~sQY3t}J}A_-?;C<x-txN7o-AWq^*9=;s0_~mr?qIb1UQH<Q6CR_L6Z^_j^|HyZ|eVFCW3px_fz_EzLFG*J9-P=<FSSFNQmtv)^JSkuzm;e6y^3IDV*Fm$_O%Y{N03wo-^=kItGGHCp>1xE6W~Z!%28}?8SQCk*Whk6k_9>q*roUYEA@s3_NS7RhsoYoSh%5B<G<!Z0D#WRl`@eiQ`fGmu@9YClDh@68ULP)=zP`B~6}(xaEX_b!hEt;eIu$w4Sl)kj{_?j!-`IwV8Azp*BacMzTNQ!?gg#;<)i!gsYxUA=v!f1Xi4O8?VhEgNaD*+B*s>O|bP;1m3t!XHaj++HE(lM$(k`;TrXx3yrL{8~dKza&OuU&fW|4l|RzI|{j!3ETwo=1Mhyml3U6iU?YnyOevtGPsYxzhQA@>kzm6-n-6U}=`d<^7BYgMq61-QZqGKoqrrM|e5oah5J^9FQ)+aP2yv8_hYssdHd<;L)-(_(}X@K`Y^5=hlf)!{xkRo!;83_;9}EVgtr0_<8z4{f?_M(-p^7!|eCh!hAe3aOHsm=>wvQzy;I>x!e~_Ffqs-023gjq5s0siIn<pjC2*r_weROIK&0A(3t23gc)Sbas|_H`h`OPob6A2N`*+w&)QU&abhAqebs}vY>$-L;#}5NwQ*EuR#V!aHOFtQ_zoneVKy0yhI^P6v8UOR|!Qg$0@R#1pXAdk(hw`8pqLK0O8^su;C6+Q?*$@z!Y!jL#G~M9+>#m4G7F~tV}9DHl8VAw@)OF;I)CX$_xgmqm6gqYy*>~V6&74E*k)Xe3!MRbh-<z)fHCyxmVVkforXOd@8v1vbR)><b62WEro|S#>UBqF88Qkc`I&dBhrviTX*9P=?1HDl933RktnW`zx@q*ranZlLElyj<_86)L4a?t>L28N(8s4n*C-rk9a}aLT}4xzK)nHgz6Ep')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_check_tuplex(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
