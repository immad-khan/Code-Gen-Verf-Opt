
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import interleave_lists as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~#sNt0VO5H|LBJkR6A!C}BmAP|;fQb~=M9GE05L#8Uffhr$?D&WTB#(HHr5N<i<Z?N2eD*i)$!Mk$@w^XnDb-N`?PnwX!m$ACFb+=lrmfqvfI-Sn--s9f-ztvz3)l&dn04S?=0QvyC00ZP30z3n772pV93Gf!cedPNP;BSDN>!zy*0RI5IzwV^^eGRLFHMN8;%L3pM0CZkLALY{kFpP2^U;+RGDn|g90bpq51ppXO3H_EA0Zhw#0Aqk>*Kog{Ep<4oe^%qVYfIg&SyuR0IYq({$63gBt9>(J-pv$$4(m2-yN7Hf<rUTqw%geRr1epPJ(N}-JL&WG_fdEkkb0?>w9wLO9HX17TsJRq-Mri!@vd*gMuQERE5kPWwJff&8w*=aVkYnkpTMhp0<Ur7dc8THUaiOqjI6qbWqbm*jE{I#a3e6(H~0{baERBNz3w=qXbFn!EJ2ajY7`@<8(dB|r7cz+*TA@r&DyLC6x>pcD53ERL|++g8(Tca1`6zBfCB8*jg|}ScLuP;5zhf`ZRm~<)|Lr_q{e4;Ln|6YAE`a8Hp4*->KcK%<03K*S;Cx&$V{`LyIo}IVFLv=zlYWOIJ(7#B$l;+tj99j0GLB%EM|gbmuu^&4p0)N?wbI2u$2?EBIDF<1Ki!{6%4+54uE=n9>7?_6)bxJ;KkY!ZLemrybEv-;BA0YfHQ!10N$%>Z1!r$d(`o*SiwiV7Mwa{e0H%Mb)=_OlxwYt+rPD8RL2(T7+Wq7Xki>;Zwmxk7)vypTQw-FW3M)(;4)erT~6I&d<1-T^pz&#2_q!*IZN!AdZ=7u(zmhf4yyjHtE|AfcMxb{4D0p`GhZD67Blx+jFU<hGe^i~F^U&aWheNA7a{5i<Fmq=Zpg`KbDt}+n@Xh^sLT2Gc@38ViMrgz745VjjJOtw<&ZNkSTzDJMd4#m!%5UJQVY)K9O5k>@JLehI^{-{hh-8yfhh+u3r^*$XU^3dT2?4#5T^H*k)%ctkz|35lB=Uga=-4#Mv|iqTRe6REWj^1sUni3!^i-Ef<0Q%GX!$1ET(h%+hr<stY|i7fxGnX-_vk6Qp=os8nU?dw1GpZ4UP4YPdfsdYIF_^<rA5PXw$Ug>mdxV`3uN=v4-t-JnMwnu|MWZIT2w;+^15nnj=i1YP&!VuSsDH$!Q0tInT#3L6*>kD1rg88hKNEU7jGs$C@Wdh>bOsK)w+rwWMNZtpPDXxHpE<9A-RWv|W{9K6OWtM7JG*oLH#X9CD(325xcgGA+kJXQw?@!}8J3O)J)R7c|y}6^k<3UC3<1b{De5GcK01RH|mhXB@oh5X{@pF3Hs7vkRYXpue5vW6AArXAHbHbL_Q>P-?u*9CL8k44D^d(WJc_?vnh-`7uwU4eSE|xE3luQq<MTyHV_{IP4^<7I!aVz_CYAsK!O)7W9*-aV1)r0zL-#1mM$Lx-~WV9%45VL*Pde^V3ZjVN-zz7W)&K6@N|Z7guN!RrA+=Z*k@We&X_O6^#>DM!o~&b0%LCwj<Fpw;3K4+n^$zFyiJyEW=G^4U}vj?Nal01TEX=-vk|}4B;U#<s0l%&ZS0x7ZMSGuo-yNP?i9nE3#<6!zlJ)jU<ISPBbu=z4fuWX4Waxu`<LQE5xj5W2Bg%2rknypFGs_p4R4@TrCLNy7UghH73gDh>VDquufsoa@ziMOsnjSS+g;bhynWo<^QUCjg_^Cg}wmz3gDYgC&>#*_!8i2fNwkUMBvK6G!lW`^JSi5S(a3fY$_sZG{>g}G7Q=gMo2j3EDO%uWz`6H4Cc))+U-3z-vRrXJ7wvLE$C831cxVRDS24vg;&d%@`Qsg0yxFF3fG@P9V7LW^Cj*gwDNlOT;1=Q1fO`<MATizXRVyQlAtBLk6bMYbd%`RY*@C+(CF3M4Se<HzxLE>jF8Y}EVcpj*LT>|4*=hz6n|`v$yBFAga79){tUapSMuBTsaOhijMR1sa>0xvHX$P2k8Mvn*@szAw%S#!cFY?Hbvi!*JOKC^?W1Klz&mo?g@|V(QG|fIkO*s3&ae%8Ye@~r%y|#NE^7?fRS(aD@0@pO-qhy1W%;rspe*18jPHCiN1DQ)iAB3T@H(Y-H-6^L^S|qV?u_3<EQ_L!k@}GHCFTSB$_zzLyd`xUE5$&YAzwwSchHWYc{jf&aYXbK*O|58jQZlKT1+U;>8)ZyEf+Pb|4O39=dr{D99ba>IPZ088>f4*<9sX=Wa)9{d%RlUMV+83JEHQMHi@e3h%rX8^(0rBFM6~mvUE&)l)$2$<Q{Rz_U`r+fL<Ff+Yv@cIOQzGCiC{Qn)ViBfx4T!%IJNDa9E^w3PPA>MZ8b$_b`<ja8~f|5sr98M67f;i6_Lr_i;pw;{Km}K{7Sq?SS70InKjcX84Hxm5F77ETQ@3BMx4w>%PxSSi9B>AOzg^357WJEn0HkASXMYc8-V&d0R!m#ui*rtPN%JuuPC8OF-<3kICa}mp@SiZI5UlyJ^{(Whyl}v*WW0*B2pnqsYUe`5FIwydRgib{{%%(g7U5qO_ZF9+nBRgeEtHMG0nKWM`ZhZ61_xI?KnR#n%3v%bx*rtXle<UOS#H^07>|8(7qt*AZE0J1oC!&BPMFPy5%8;~rT1#${T|B#9dTeT<lo&x46xh4akAqOJII@W{qjn1!QV!bA~9NI2sxv9~j(<dlmew5-6g(@pAjNf<GUuj%6n+PjaK&4|a0t_(}#1x{|h1LVt+yNP}g$5(U<Lj3oy4iDv$n7tj^F4?wx$r|_t;8%d(A~m3-^;!_Luk2&yqvTYVI5`o=wxnt~RpBAp$K_gldYDR0{$|=2#~$Kr#GbOq$D+kaQHN14vl7Re=+MNITKX}WMT=uaXez?mRvAkAo>kmUkY<bX;5*oEZ*wpBqe9-Y%jX)g1^CibzQ+MRS141shd%)R1o*4d+2(Wq0~jO#z5')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_interleave_lists(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
