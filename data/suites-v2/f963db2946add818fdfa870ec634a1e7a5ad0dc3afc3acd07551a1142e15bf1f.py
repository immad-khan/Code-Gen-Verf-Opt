
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import pancake_sort as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02!=~5gw5Z+)rVGq36V1sQiHV}@0DX-(iabjEq2MC12RFcZ!N>LT^KUMSJui>Xi<%RqNdWwYZi9W3~l1AFmEb)&vGpp{F)U8%u^Zw69qp^DB{RbESy}5P)M3=w`fjb122<*sTvk?MU3Gm~G1g>0wU5&=?1UdvhC$LE1N6=^zXcK4=pmEt~fyOF<PY67aNMcH-af84(f$Idi{WMyVzL+8K1~iTdd`w_lB8eXed<8TnK0)BN9Fk9!b|j-oWVZ-R6PPr)ijN4;0C7lQnZQ#5j|hBEfF>;#2>b@F_Xx}rpc!ZMYj&RiuYZofEP;mv77JXzCh!Y^#{|A0Fh+priX#G>a=*kGxY7=1YuLyY0<`rRO*SLxXX^xL71>5V*P9Rli;8A0USVhxGv}T76&zYv$f#VaSd+ZOPXwAE{~1Wl=mMuTW}kvb3)AKq_rQbY^c1stQqVQtJNiqI8jEX?1hE#R?t;`^kfsa56b<a%O9Iabd`W<|JR>d2o)dThQk#+<xRTO{KM2r_#CMJVPL*iMS&G*LNdAHd3C1Alh+P8DuvT7w2O2X1{u`1}{`d;N?n!Rh4$!^@Dbl0tfWR(z>=WSQ@(s8>kvy`k!hW6;_!+u0B}oc;6r{j{PL^oPUF_S>Qv$U3jEqorjOk2)9w~En*w6I_q~3z8bq!RSn$LV3Dl!AKS^UtGRC3BT4IBq~n3|k?4`3GH7G?!C#M~9bG;?1D(fDbH%~+W$CcX(IHdkz^9!e4A>b0n&Z31^eN7D_QF5{au?33D}oP1N?wi@;>wWcmW<bF+ENHBLku55YO)IEnh*-WzyWb^j|GJYw+o3{2inAIGEQn3ZlZA)$`*m|(xc#X%Gz&HUFWoit2<2O1*%ftJ%MSu+_8%egUuOL9SnQUs=qO$pAd&|~yAG`w0`7J!wXU>Z@eF|&bu78dBxGnIFTJ3>%wdG5`^mXqiUU$smEjB8lkv#?FQ@jhfpki&*oqA=q;u74J#K>n5CA}4w2rKGu2k0?ITl{nJFE`pufMSJsqs@F>9s^5}jqDsYfp7hJ?2h3v7;(`t(0p;x-J$Bjp-Um|UXnr_+O^`kPb<WpPc`~<VIQO_=tmCD8#VezAkgO@)#Vp=F+PnG-wmAXKz^Lxk1|}SGl`Mop5ceUKu!0V)Un>feB-Ub9)1n82C3r*UC`F}p@wL&Ws%*9OMq~H&G<UN)zu^xs@ap}+m>3hwfq~?b>4VnXxz4qaSa1!yo)k$YA!`97v-h!PNZ`$dE5YAijqoNZ?l8Fi^(SB@8)y@&b)$Q7aSRewmuVM5)Xi>?9zxN)Q3BQA+dSfHnc*WZQfz$0p}#G5ntQR_AUk+r(Bc74EPV|FC9V&sya=1062qjm*6?+?o%<#*{3NFAynHnX1l=xT-l<27*@k6nt7LeYKd*sWn5V*5wQ)IXHwthO^sB}qp5?s?)3rJqc{YlIF0qhr#Nfyg`FP5wzi4^Jce!8JT;Gjwaw`Z2c#1_c;`$fhGi1f4RVBK23$eL?Gt+O97$a8=W6B_cFtyEs6>{Z&(tZeY5b5n<)!9a>WS16Av7g!@(4kxwRZCAlcV3Q+)X0KP+|Jy$Y}|6rl$au_oQ4X{=s&-$3e=dOO69qkvh;BO@WHzoG(FksJIK}#ij6du;InMl_1A`s{>o{-dDFzlifYh34~^MPrz-U%*AafYiqTomXgbDJSrYTs=G9$?pW_8<60U41|IwFq0$K7AA39iji}f|p{W4G5qq?;K~V+9GvJ;9cc2V)Lf?ANrCCk~JHWRdf`e`8NEpyUoZww(M?yur5MPB|(?yuD3cKbKQpL_1bwZf<fF~sMaO_BKI)A=#qEg3(g*XM3*dCv8tlwrKxW~(%;L~$^{4OUNpWt(qF?bp-`yG&`ZR-2vOw;<JhnNamN%Y`Ntn1N3zzO6d;=GyDoWR<9+k)@oRXI3EGvdMn3@NRa7}c6y4C{6|>s}fESx7c2E4YEJk53K00ERO)IE!(^O$~<S2RnEj;7x7d2jx<!tU{Da<<QwsyP!;ht@0jW4Wg{kqR!f8jmlZ;{CWG%A*J|()4@Cc!8zCWzj%6_6{$_2*H@7;?kZnJDnMgbA&Gd6T?M^Tjdf<^Mjc`kyx{3_*}Vg)bzmHUa#3~xe(*9Dm%1}Izy&V)!2ubpX>g5ip{SC<GFCC|S%vDm8&;Ih<juZ2+r@I(eU?=+ch01pvF@Sg>jJ9bq3eF)TD(7P8D9;rvJIuZmx-es9+Fe`-y9X=o%;0GFTH?%*;@72Uqe!H9{V$=n2BntQhk=E7-w_&N@ImFul9tt^^KKlN_kr!<}_EX6=~uJCJ+-u<gw%&20OK<=5Qjm=YW+Y-ji3l72(N;>b9j<u&+L9YZ#2}8Z^3jhu{5>2cEWW-l4WY#N=up6G;8_*kkY*C|7$O3yF#}*m*~|!MJ_ZIcLoA4&;r%!x4Q1<grE}<Nw|FJT}D{Evzv<N_Z5eIF+J=M=m|mLj^s@5D?=B<i!Sx>?g~2(ciK2v~(-;ww+1KepYTCP~SusPv||VF_&R!dqCU5TvD6c9ws@E&GlB$#k57}mA{Yr%O&bq>x)}d9Fz-qBC%|jB&m{bVkRtNb;{PbMgNWvtE*DOtfMM5I~Y=0sfqu>CEyc;Sx~mwT%|64%TTI4@g2ffb?q_S_+_sO9RtJPA*@u$nWIr&fzvWLU3P3kjJNKL<DGe5wshX)FTV?k<NYCg7r>DVz8@{+_&)G;UDV~x;CYk8eGE=h_OVHRT^E0><S#!?*>BVur^H;GdK~HR9`LsisQQAxg`l*LAT-0qhIF_Ywx+(v#SELjOUqxNadv4%)MofL;iOoa4>RK{BE~&+MI&Xou{zl1n1<^7ab71duY=gHd&a!7V{}`GT^C|I1{Fh!U7*Ew-5DJXhTpTKPsjN+q0RYO0;%E&tddir$M;4~$w({(<dpseCW_c-')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_pancake_sort(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
