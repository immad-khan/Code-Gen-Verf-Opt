
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import divisible_by_digits as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1FsZ)jC@7{Kx0=9cr%^7?0b)2Y|LSIO*Fl7mLAkTL&k$}pW?gPTs<QK@mZ$taOQR)a?Fg@lx#gv1ESk-oTuFGhqd4f4f^fntMFcTi$Dg+aaOe1GTO+s@A2R<XOAch8%Tcy@Qrx#ynyJkRg>opW~mkWy;(r0d!CKUNmZwF&3jn0lFJ668QGJO+~?52nC0m<}`eU4El9wqCs=^KsTYJ@H@GX0kSuwVABVWNjvEGp7QpH1%)f$5#+vr8NhhV3pbN%~}4zFQ|r2UcmlXZ$T~8!P{^YjzJR~hYz3?K84Sq4bDS!&=!mb_Te(BvSYhoOtLke%pUZDUVE>ME%qA?tHHnL3)<8Nhc2#9zF2QXFP@h*cq>LV)WT6{hEL!ubi*$&g}v}W2#R1EM4%Dc;12A};XT1F2*V!O3)N5qhoBMOg%&skXW>h@1ec)`y5I)%z<tQeW!GRatc7*39!j7Rs-O;zLo>9(IcS3@T!XtX+dip`Anb++9EM|X8ZN*$@EhEPz+{dPMBsfm0jJ;#D6vmcV-swFZBPXfI0DUZ63)R_&<<Zi6uyH__!;_Ox_#ywv%n9<a2OilIJ7`3M4`z3niwxa4KzU%x*%^FM;8K62GtO>zf;EZPz*0Y8SI7#?1Oip6+VUz_z}9H5BlLx$jxVyFb!5h5xfjFP!H$eS17c<(8elQ2PIGm??Es4?eDG;g3YiUUW3!%^V!USLI^+zHoz9Bf_i9z7B~r~pabr~0QhFILr@GQPzHM-0=3W#{#iE5p&R-jZ#F-G0BnF7_yd;B;WUE}3vAB71vp`cT;un7HV;7gIS;@OAt-|iXoOa1gNx7sH=z##c3d>pKo|7DJs5zg^LdwW5YECi=moWaa|6nt6Mllpg?yl}7p{VTAs-&xfY2hF*P#a57qe^73D;l%0s-~_iXZ~b&<kn_KZOvqK{xb4U@6A{nxGY;&;y?@vpEk@xB_Z9ZwB_kVQ7Gh&<!ms*j@M*npd*BFe5lL67L)#-anL3EumUTsFqMIp<1OgRGS6yf;wDmM`Cjx%NQM)j2O)MumB2SAuNK$5P&7H6qdnqSiuOO3%cPZ^uPlcV3T>o{Qwlf3$OvoVH>;&P0#|Tp$*#M5_CYXq!39VN>YfV5J@2_UDZCg+c9_I!84o{|8L@Fj18QuQ@}4v$d-^TAzMPWl8`+<A^Y|Sv3UoPR`=p(^50a%=ESzxj8QSP?{ChH<IX5LYq0BKUkdijy&2uTa&287mmQwP4Z#@h#dX0L?!~(Cr4RgUS7$7xhgly=>j%&A+?*4`y?AR*4EN&x(VBYw>3DC>o6yHUNAI9yeaZStvc6<}$@<Ej^{xGhw5l&W7`t9yA{gHqp{~$B)7jgVR_c@IPp%elE*bDt2F|OWqFuR`Wluv0o`GlKIq5M<>Qa)rBy~yZQjdP>a>h*$Jw3*LxsE^rw2}ZV0a^mIO6zq58yR4HpUSbt?d0PJodOtJglDC+>*VeOdfS7qCT|bwS67TnH&uTI&Y@U8wx2<!jI-S3#IE6cna(&<4`f$o(EE3tF59>3LAt)jAaP*sXT`o!uCusw*q2J}CAF8-UQ&B0slC!SIM%(=U7pgTLT1J!f+~ri5<w+`s()|^V}sPP5{Z>WVu{2OiB*~+ajDZQ+ZyjS{KtnM=%*Z*T!v=R)3WGfS!;m)jYWIRdIid%3ie6MZ1fHz$IR*Z$mJK3l_e`nR#uXgCqh=%^KKPmmX%GNZL48F9Dp~V1`Id|ha@YHIFY4We_O|IdeOS9QaHt{=W;!F66$-@&B|16SYMlZYv|mv-lq3H6zf2$_s5xjWP&X`cihj~#7-Px<-Qa=8X!}?g;F;vsT-wkl)6z#-I%;?EOpOF>PtrIq|GjYSxI1)z$}4TrE9{|9O3qKnFo~sEdg2rw2}awwgByPfMljk;=aUviTg_8{)CGA{5g!wz46GI=JDKQ<V^Ey96H<L91;DLs*F7%&YgP=GSwo5gOb8Q3I{11loSsCvZJTxR_=R}s?IF>M&=?VnPt?{WD|kEUhbKbgrg+kNWzhXqlO)+asixk&D^RCN(b(zK<i;=%CD?+?$q`?ak<ne&l%HuVdSdYG5pY+zC=Yv_a&UCn0x=ys(#jy=MhNy?jY-mO4`>c@GRC>wth5pvGY7{slcQHlL|~KFeMe(Xcd?|3|r#9#C?hTO5*+miTlpb)bqSAU4Co4H?d{-{Hc|n$b@BCGVGOvED2c>vLs|B33*%+vUQbsZpuJR;=Yo&FL7VuzM2qm->i+#V<fp^RsZcee;S7Ye@`RoNm_Y$&;KQ_x*so7={bG$b651=x?1rlAHYPrLYEPGMlUx@NmU_Lg;W(vstTzphN~)$#7m2mJzh+=gzIFyDw#z|W|7PynMF;A%;H>UsxMh|4LF!H)Z^9bX&tZr1^LOy2L')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_divisible_by_digits(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
