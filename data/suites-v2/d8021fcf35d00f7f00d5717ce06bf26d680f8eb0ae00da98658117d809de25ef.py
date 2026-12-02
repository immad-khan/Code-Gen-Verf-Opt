
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import max_sum_list as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Q+S&URg6n))2Jp&9QD1$2sF)E@G_qd`X8Z<758j#2beDL8j(O@MSqcL%d!6k}Ij34d`A1)EMh{h;JgZiPOA4-B-FcO|iObikO>e%Pj)UEgG-FjWGyQc?!&b+R@?!9%ls@Zf)6h*UYn<|YzOL_pc1|;~IQ~@<ELv2zA^m5q*KtEt2m-PY00mhp$g`WyP6?)7w6Y}5+gDd)~av26vm`l~UYyuB7&Qr#N^9;()Q1z4vE2?H%>9RVnsE^CAdxhPr0Z&<W@G1}PEQW#jpak$%2+Jo13<3@^vnGcFj>FGhW{MB=I;R5mPS0Rj(GG#K@}T7gwaFfUN!)H<z<z-J(~GdgsQZM6W|#sPG|P5YY!^#ICCdSy0FG)*lB}wjIi>*)1b~!kdU_>&M$+`u73N`u2~#n1>91b?vVHqAU!{d{fce#*C4II@_GCl`@_UK5*38$+DduZKpZQwbZ@!+IWWHAHGxC)zKEUkdkQ~c+FY)A==zeEKm(hgrjQI`t@u8lPb|8B)G<Q;z-15kyBkic$&_FGU*R7wOYNrkZ%oK?igPodx)3|JLV-@kXMnz0~CIMX2SYvV_fc8&=&jK6)I8qcqA^}l^2o!Tqy;R!LG1r+B=M%u>r#COIjf~fziQQowji1w`ubN#TGE>a{^_s9(VrjhW7qjbkt041qNc_?fcBrEP#{iB^58fMv$z$oW@0@eJu*rZu0ef+~;{hiCPRvQJbnK~&l~{5*4?YjD0B{AjBZ0dHa09oy4R9~u5iWZQ@B-isE_*K;k+I|}9`9^Zrp}S6$cn{f5eX(lRF{E8@eCZ1J6OEv#6VbMh^;OgY_K4{0q||zENrMTUGf}YT%Va2n^)%o&MRQ=G$X|+8%2wSP+O}_Yu7T)VxV_1^q48b$a+%?K1^Hp1ba+a7PZAcA8>)ZFo(T88TP7^04GOA8J+?-H8R?tsC^m$VxZ;#&ft;H1PlSrGE=I#c`hd30=5)2Q5ON`N3PL~vgGaH>G611)}7lvJUpEI2H4yHEi4-wU-9RFkGSj|{9FTA&1H|_=YxQirc7M|xD;?%Bq^U{7<2sx_!phXzGDAsaRxMFvRk*iF0K_+-T>39p9xN)w*xEL3HYZ0>T)z$1X$?lD-7<e+@6U#Gp)xAsRyTNmUtQqb_!gI!KIkF<OsKyOHRA&;8`ao<=sg8vbJWS=gW19mI9WEg4Y(&TB2sw%}5=xx}i-<pibsR6xT|Jv9L!Omx|mWav(zes^#K_+Yz5KB4vGVhc}CwS1is$M^u0llw`f01Oz7|V=aw!g5u&bGQIGQV(T4U35Wq#MQw$St>|)h@M`89gpOM{SG5fe3l(`TxuV*W7eV?GWw@|$z#(WJAkYli0HH~gumW%`K*?gseoM-TI%U~-J0wDHK8kQ?J7@=_ZjNoZ4sd-=xB^befTt`=-0nMo*1Id?09xHpIxit|%pvoQfSY8|n`S`w>}$%`R1$^zTKRX&S{qN@9EF5$W6EA>L1kH9XCh>EB7Kcst>7J$(Q#77MAUn?0uUmr+oO<p&F7P7&&l%B3Jdd7moZa`pHi4z7<%u*f>yel;Ny41TsODly@oI;L+kvcfDcAGfoV=)q!XJq2(akXSQu2T1l$F<8*q=z-cim^(eRvx3hmZf28gI*GeEc3I+g~y4{$$VRU}zxF>N5F10DoC1b8?nn4{neTg%^#2*f*HSZE^TOcTm+NBN3W^1B^jwIqKuy%MHfYBy&JTk_Qkz6C2rtsT8uRBAl>PM1wDfJ$^qT$S&wkan>vD*s|tQkXcVEqgVF)K1hQj{}|nJShrE_w?D*fM)>DMxs80?n<D$Z2V&NSt_P^9<bV+h2{bNXl0MQcdcDbW(6*`e3IVL3a9W~V;HEFzNSpjB*BGU!dH^wb>@qJmjExPC$x9%$D5w1G@(=>qzUcibHWM3)P?jbxgC;!hV)}dDu7NbH`ez()HpO({3=uZHNfkU=(C*_C^lVl$(;q2z3=I?(^)gJ;Ch~(OHn5U(Aqttq-dqS>Mg)pz}q=#vrk@X%rURFaT>R-J-zDMxj*mAa;K~#DxH`bPuSsm4yi0K0o`U&xW-GhDfZcwOr9NLVUz8}jn(^rb$}0Y@)CJK(9-lC4N|C@2Y<2CPCAD~)sJ$db;y`i3KX&WlXwA5Li2p<0Ut-M`Cx68Oyz}n)hAhmZfMR=GeqjJi5{cGT437E-k@|$&FIHLoqKE~b<=Z{et`5@<d1hp_bN_mr@jDe0DKvVC#4IImqa@)jn}-dpo66R+3$#BgxjxnuY0{QNIMsg&FxcbUQFrOQj8<N27Ck9m|F>nh;#lO6|s9Y$)67`K-;rY6i`N{SjhQOnJBpRyew*M^iJ7%)g}PmW~uK0-vfS-PfzHbgmnLqHBM5Q@cL?2W(NNvHfP&~-T-I2bzk3wCc{f4$Xk4gjFnITY@^_qp3Tq_e+F!kNfaOx6f$4!6Ab49i!9_;Ut{SOYY0Go)7)01&EBy}kKlxg=8t-XD2wd3Hz^d`+Q6tS4joU5_<l9g+x(GC8v#(EadM(t%Y-cW|DmHy<IY{L^7CFRla#><xmo=qO3Q9wu+8M72dA2@-U?xqe6}pcKPEMKROd7aeO~vcNb9bpv88ru8{jX%_Q>m!Bv_powQ!So7iyyZj^rkJ-><E>A@o__4!};pKeA+(5B)>q`u_mKk>6dJz_S)V7?OH~E}{aCRVyz2=^x49l@<Gunz?kJwi`B9J(ZxwLRd1^&sn?~iG|H;i?76s2Q7ZG+v0-4?$q0`0{THyfE5^5@me?MR*2q1=}3ofd&C={36QaVz{HAp)E8zb(&;jvo7CF>h>0q65;iv(uxBO2&+g414DB`BG-T*CP{2^Mg0A1tbMoKsEsUvaF$i`|1?-*US(y;bW|!@GvSq20wQo-NccFAhnT(0`{=5DkF7|F^A~!7+>696uwRdY(mSU1!=ciXhrMtxgA)N;Srsv#~^6$Wi!@W#g@0%~lE(Y{%-XyCU0_<2R!*y`(6z`5tpo%AI=_+25*#|}=e|#t;^)SFpSzKvz^u<<KG>^r;zSplW?6%4A`e$LCM_`@*1N)d^I{')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_max_sum_list(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
