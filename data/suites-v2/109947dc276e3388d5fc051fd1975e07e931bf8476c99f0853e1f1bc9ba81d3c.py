
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import intersection_array as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~dkTWnNC7(VUZw*?|8w-<y&jcAOCK4?Uf2FW%Btdee_we<mPyP&PWX<6&>PP`>5QM|mVXkv^Pyc_jFtzv>A#z>+u6nXEnZ~NqaGd(kBW@paMoH-DZujlOim%04&UuF&q2RzT)lv(I({uwPcVX*^%*ToDV2PgnYYY9*WF&cc(`GhWuC(!wz8|ANzgfvv5x*~0ao`}o~g8UMbCXsM8#nx5_HDrW6fc1c@(a;e#Fu7jq6j0&iPy-=h^zBJSdQbgxIZn)CUN<n(+6CwaECVbDtgzGI_vkcSQZ~a`%`rh`)|v@9;&~MsROXjs>}A&90vlW!^BS)qwpFwxvMVap=0Am@fjsC8rh{_r@b0_E>oZ&Wb_B(pLwyfU>>u2Iu45|5@4SEO+<0G*otxP?8004W*^vW5rcyt6PGz`dl{}?ve*;Lh(*2Ds6G`R<KR22R1{xu2=kP>>GWu(Y_FBEou#8k^Lv8*QfGYu4wT!nwCRZ`Lth4CGKoIF{Aa}O7G^Ci$hJ$UybaNBn8o;$`^W)yq)cjTfRs+@m&|`mHjDZ&!y_E;BVk<GW_QXUe>t|#mL>|%9{2L`wZmdlBYC@6~e`9ot&5{YGF79q=Z-9A)0fq{vB4$UmWSGU>0Ju?}V!9CVvlmaIa&ByOnXYbT2sVC|?}Ai3ELp<R^uD?N*<I6zwgtuQv$cJ*{aa?pM6=}!%KNuYK5+X(mD=H9(vlw;8m`Xmp$kNpvoJnesn`2w=nQEGmTg(-ggc!4rrY6)ZJuRn#DHiM3#q%Tl8qOAmNsD_G%;9ZtfMb_=8itbcWwsU3b;)@vwV2**45*{R<dOi_BwTEm5TVHn%LOQM_!HTF6vG#Fmrbn;FxV@6-?#WhPcd<Bqy#uBL#0^pN?{GK|qraNUNn4&P%vFTe6;11UN2tK^*H^@u|c{ZAzD8uM+V(*(|6(Z0=m?P1?ro6Ndr~+*8IG1d-W*%!Wp0Bb3?D<fcUCl80^(nPkkM@$UfK1=t4I0oV@c2Mhr2Ou<UIkIHFGm9&m_3Us2@FlP#KL30e#LgvJ#Rf<C-7BOxTwJ0~690V^mff4RT$XyD#{UN|EzzFMl6|fsH2pE<PCs+YJ%%_a^UE10M4!|D++!O6tSE5ynROw~~h?Sa>pv#HZ(am(bSldz*Sfb#vlGvUki(BHofN?;LP5)lN1Yi$f(v#DFJ`EgLg9(W=nZl`_!MRVeR&fkc@R0-=keKP}QV43FDAE%s7vAKV=CVX49|_lm^rWP5gs3fj;#;$t)@1Rk6hczAk}aFzexk=Ds3gcicvTEJ3Cpg4r3S=TMKg@pz|)W<kQD_T^;NTgI=~0a01g2Tdva<Qdv-$;1XH@U2R-q{v9_l6yrlJ$7^9R4wY`8eBAu1~vLMJ^fa3s`hh`S7+nge{6myw^23Oz~#<fBH5x`@B#{owG#DP5ucmnWbbnG@qEQ&2^y2&M0vJe|sr=JBp2Y4Fr4B#nG>B#tYQiWqxYgW^sJ4=-kX)&9Q+)zjdR&25O`PP8{0v?aDHFzHIqL&~?5JSB0%<Fa<mH14~#$@EUAcurk0j~p&0bT*T40z3RFEyp(Q>n^qEm8`ia1N`PhO7;pbo9hp+uvmHyupCP>=?Y8_02x3%cLT}(ZR>7&ajzqyi_KMuO^N-#SbP}5kH*b26Jit8-TX}?=V|`6L1{xws*0&6kc_8zx|1@3vbDmx8;nlN)G46H|dN|n;P;9G;Lbh5t10Dp=sQN6%|x`-lVkIir8E~i8@`CdU&9I&^Awr@+M1EP5?dzd<6Iq@PTXsiAyI&=T<*)F;c|*0`L{!Gr;G7PXS+gvKLc*UuBh&rz6GD@4K8(y6`%7n}_^PMiBo2Mah9J`6n0Fp7K&~2u=~sw;Fkpyf8nm)ZVTckmy<kGbBzSKjDvH%ct`}2*lDWbShSRwPSjtL&cK*gOECn?*Tsoeg^yim<N0Z_z7@Q9;|GIJ#DR!mTE4%j%Lj3zsz(ntuF!@F)ac?tgi%FdNttxipSr=R{s~kDZpv3O_=5PkOpB^ORNpEt6HYQz;Pw|k_?=So=$i<B=P@<CCSB+Sm&r2aWn~2TkC1l_0zBzx4Ez96({f88c|KwhAt<P@YXe+WXRzKxA-EtV3zqt>{9wxOxwzP%UgxKxTNT-?rRsiP3$>T^T9}jd>>Q5AEbHUA3DVA%v%$ieZ^xRnGMdqrMyl!ItOQv9p68<m-^n^%$~`<tvpty5+j#>pe57BsCw0zbFS^6jlVCHZVuQHoLnnbgj%tptQC`d>$#K?n0)8?FW`c_H27{W{44dx>V8jg-$4C%I#L`nZTwQ(^7s1}J{jwuug$MKd+f3!o9Aoi{~LaH^5I*0YcJh&w(rDygT1xm{@AH+$8PSe-S_pv^_QO<>aG3r&7Y^wth}zbw*LIl-_QItFt7M;9V#E9z45TJzKl3Ef@v*hq+A2@-*)v^ilS0jDN4W-LO!WH67<*-FXR<{lAPrK17Hk>')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_intersection_array(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    assert set(out) == set(expected)
