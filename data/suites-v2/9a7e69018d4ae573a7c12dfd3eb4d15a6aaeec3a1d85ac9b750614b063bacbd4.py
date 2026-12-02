
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import rear_extract as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1DWYmZ#Db$sv6?t;`-&>&tdNTme@1PUu2OG4F#=CRE-yb>W*Qwb*7Np{I(7H$ZTAyg_V5>j~xegc1>RVyG7FM$OApkF56K?7>lsz{)%1dQ$LbB;asy}qw`DPO$yJ@)bO@$oswKKAT|r)#y^_V5B5{Aq+D-{<+Qxrdvl*85k;F9H8D|41`BwchM+lizsdt#Eat-T$#_8_n@#fhU&^l6^YfNMH#MH8=V{mmlf^?d~%zj`nK#ZBcwX)NG$@cKWvh<{$9nM?AUAg?awa>9tntiT)1>@`Xp5owa7CDcS?}J<Vq}H`n^hfPEWuaV5oGQ;FVRAo{xy0Gq_P2cPTkIp&q%#Q?Af0M0PM9D%CAzeU$7*2&^e6%%FgdOJHcA`Wb>cN!A^p3RovlSa<mfo7*AE7T92+<0oef1OEKeRq4~Xk2H3<2$w4>HkD0^k<N}K~0A&{sMA0^5iBcZin2>Jh^3f7^3$c+l|BNvHJw+0Q(J+*<*Y9a}>6>Uq{%!{=81`4xZGZcn44JgyK$~?4l$Q)X{A`0iqC<f-ms|2t(Woem75+0S=u3>HGT&Ncu{DQ4x@dbXnZblNCCWz!*u7Ju3^cyE8HD@bT+k{PLl5*In}KSPIr#?e^wY{h7_Ey(W+}pjC7biVyPSA;)BzoU1EFDL4*eht8uVgGXfOd({Y$x&2G@$%cL!I<f{%$L~E!-k}f-mdG9E#4oBbM9Z~dX<GtPmT70q=nPvRwK!Zt@=isWKp}FrNycgFu_p4P$Bq#2qWE&O0khC!Yg+qd@l9$0!Mh$iM!<W;m*cXqA`0s$B-lsPf}-HlF};eI%M(!Kh@y7lxQ_7TC=^=?spRK6Pd3apCluO-<jO{mJsvN%6Ft@@^gw%Ae2OQh9g>of9;8BR|0GYM;T~i9PWD)b$Q9tj;Y82z<m||a#3gcCiC7AuP;aD!lD?k<OlLhwhI(#+6#Bw*^~%oo@MOP%r^kNVV+Z2wYW(+iJ$5h_g!_B!0V1e?Ll$4>$s3eTs-`NoUy_);00$G425+EI%V*<UCXdQhsN|{}G@DsvE6gTaED>5z@)A6fs_d$;lKwb}&*Eu;4X82JLVm4qJyZQ!;fMOwBBT2&<o?DJ^nU*ixqt8kz2CPW_cl*%f#NyHomT)|*T}q>ah!Xc2M?_i5uKIS;|NqP#qG$Uz-{K&;sj7W;5r*W3xue$VN>MIi6Z7JPmh9PqG=4D2NjeKEqykMqi{`0nmg}h`@&?~XA}$UG!ra!e!Xt38EQ4FGXpqyrx~!2;%OQryV6X9JP1O$>H=tT><O~zGsu0;6SOB^K<-N&@Gr>yn<r>!{sX!H@&pad{~-630vKm!LO#0lVzevhVG;o;$=59n&tG`*G8A8d+^al!4O)YHOqQwPL3=vXCAcIk)<3c)5VR#2A6Ig>UDPG#JIK|TCLjS*xsb&IV!EAm0L(+>1^BjT5fGfb)mpr|h+`s>gK~~St)`=rflh}LLh)N-(W?Iw_BJ8Nnb1KA8yuGrAT%cLScbKJ$){v=qhe9xCICA_eVhOItX@NNz66;4ZPkSCW^k1m94KRRQ@1XrW3_~3g@EmIzDtp`DP>WLJrLj|xeP0l#p<zyc*!oVu5e%WOJ2ly$**`(i<bmMQj7Vnz^3f2(|y+vS3?)g%t(D0!sPv69aeN3a{vIV%52EuK>*y(0h+H-@-ar}TQj%D@IKW@)sxKZSKkBU_D@m(XTc5qTuDEXt{d`5_}MDX-dW#G$lZHEh2*SGMCWl`Q?+$X)lr&C7N1bi6bH=E^@c8&)s47bSH|_aGOiaZ0UGM_3I{rUvu8QwXJGlC<;CY&R=;Nii#orzQ<e=OHavT4>^|H1oTtXgrKPZi{>`PdCj5YYKwqZnRmKV|=W(`JL2^;IL*BbNVtwFS4gnLFgo1Xv3?UOD^Ct6=w7{Gi&yL2oAg04B%AjgJ40xjEbtz(}?FQZz*khonKCfHuclF}?x*`A2zU3%E)e&iOgh^s8H2bG`RS&XS^khAFo<Sy8Hhshr91}Pw5b&N))9n4oWvX`-{gZhi$kbarpB48)w)UZ(8$rJ|bC=h%%-6Pr;A*1)0^9L|tjE=DWf!#Y@|C8l(L5wx*wWRvJR2KRAX!RkdQjMUj5FSI1eV%6nU6Bg41$c}lEV2w=e*;}*$C}=_NW@RO%0<}a{T8M6cd1*jrDp{;Lik)H9**J(B<%%$8a??*LBilHH!80qCVCMI7-iaz3j3;<t`tj<iLF!0IuKwJaE4f09SDUM*Xh=z_kkCK2x+vp#dFNMAA6u@;jp|cms$mE7z4C^Bqn}CZSwYo_ZWK4L53rE<W52g1w}#kvjo!mkwA4z&-ln*#&@m)f&-nKhXGgnH#H$_aU>mx0*>F&fu8Dni=gLcoZFtq7Qet_y|utF8HE)8os^DpGD4cxHuyTf*%ciybT>=_MM`wMQL7Xh$gj*CbdgUY6<2xKYhfF<*Cg5VUQ9_{3rk(;{de8M*wh?1JI2<27u!Vl{=zr361*%wew#{JjrS51Vd0`&ZPsf12DT^nx?^1U!oe1hnI$nmWQe1J37mu<2;YpTxu|O*vs`!Q9%9#!tjDF;eQ6ei%P;RH*IB53&TZQj&RZF->M-^(My4SrhFf<O>W@7N=_!rZR%bvs8zHT@pXW*R7N$Hox=1tR~0)kNZ#bVjI2EVSqdH#?L@?m$xI|iUsF%A=W!<Fq#Bnh{I6;Fi*V>b>?P4-y~T-swjuFVUFythWSB5A6Lhi6YBKOQGyF^jBg1iBUn+LTDY;ogZ<h0=K7(1BR`V|$DHw+53?}T^(+=uq<3TAZ4<iszf%3@lTR@?rLJ*(%2Z1t%(%JMy%*9F8l(?Ks<*dOZSFkAcrJyl8=|4SI!b?;6BX`nQB%9Z+9(Nr6B#|b?Gm~i}((`qoa^DP6at5>ofd6v<?vTF)z;_&gXFx1exge|=XF!GSlZRWu@qJ`#>Am}|(g@8}hda4)@?CSX|6k;@U}1}C)DnA}u7d&pJ6_Oc^jCCedG|IcS93jY>Q3aZaXC#C4!+2*apkpV>2ZzNJFm#7RfL!5iQB<|Ehz&=n0yyN@8(dndpiNJO9Awq!4y6lNhQ_=_leipiiV47w1wh`e-Wir^cDRwN_IjFoml>_^5w*l@{4<}AkjqFy^4PI#xPu&uIrX=xLo-2{uDA)wz*$6B`3aRRhH8ce?Xr39>3buX5vj|S%t615?(9V;>1K98P5}-itR0w9`i4B1t8uU9{yb6AS>&6Zk+#!dsNj%6c0x)gk^KhvyGc;4u!`I9+Yvn!o146TC?*hdX;nWwa{@Mm!M&o8<ePg+&|%zdQMZSd7!(t%nIJL7G)wU$9QBEbBD2i5+-7V*QpCe?9GFNab69NT~6QDMm-Z5%S1{8PD7FzXDj;lkwd{UHL>}1E1+<xRWfneZ~FzR!uX!A<msMx9PfZpJg4@(viL3l-qQge0N_Ioz{BB>0PwNCN&W-?pAH=k3t^xt(Q|f3Y<y{y&*stDqBibG(8NE=%<#Sq{*{Y0`c&kit`0S);^Kpk;mRX_@KK*V9$tJ@G99vaVP54fK4Qr;n0?;^cg=V5')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_rear_extract(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
