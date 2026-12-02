
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import get_row as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0>2Z){~n6~BG=zWZLg3r(8J25C1N%Lj{pVuK)2glBiHYzwqq-fp`TV_0MEzHQp>UY3QvZzd8y2ys6c^@~&@5lIY^NP<LTo+grLG{GRKYz!MCxc8H&#6KGizI$KqnKN_F%$@uGZXyZ8c{6io&Ybf*f96lQ@QUL&)9!^r^FM2DT=>l*8j6d!E{f|SFD{C4;ip}~xHXJh!?-mpLS4z&MKmN+#&y$$$cZb;3EgTeB6_#pO+QcRxPC6>-OQM8$=H?FB?Of;7hO)fr-CUUVeHZ#qKk-zsX$;oSx3Qgl!E0%1xsG?18*;qDFz+}8<uYw$=5}68Ohp1bQ#ILi0Iw=Qp!?FOJH_@O$S#GrG;3a+yQDtuQk`90`bx=>FQiOiU*^}MKnSt)XmVUQ?Tr#SwRsp?*c^Hkr{MFCFu*rR9F?uixu;f)6vB|QCt_j)BGm{EhPO~U3{sC{u}ozr)yDIp>C^~7J^NsSc8v{)`w{w>psTfVjQ&S>gE_hycQAdA=*~7ip3Psx7Z`WqGbeFf~kcRSe}Gv;8wOL-%-&k%moU@>O2{kf=gNI9553GTj~W?qeOS3F|`N2#a`VtVnw(`#a2MhT(KtGekj&d1Rl!3x@ED3H9Uss5~6)X7aiVLTA{<YR0GU})S&3X+$umdk!mWO)XXL{uhX6qC;YUJ5ricI!omBAcM+bzI#8_cBm(%(6@zc{Yy&{QE+#Wj5r9f?R;{)=mQ~qP-_kuNr<#tjHHQlny2)h*@v?)9d)|2Y@>9!|D?NC!?gFRqIF-!OI<?v^hci`|69{IIEDy+y6;lbYvymj&bF4F4vHUT0D4Kng($)kib4}ee|BW?d76jk`abRxfxtPFr$!O|_LhV9Q-|)q-lYf-fXM3Ekx)0-S6`vB|_(fewp17{<Y!mPYr7hceGvVeyk@UKzSwvHDaWi}w*VUeE?hK<tDPt&v<H$@Mk+Lt&?XO!NSz<eX;x<mkP{N4fE+^&DlsYY|Fmhh3%WQQ8yZQtcXDZmBBy5Yb8d!+&FbC@JaxH^)L6$816s>A!F{SVD5-uoswDBzMv0Iec^_k8h`Jf`)3%z_8$Ol9v)C5qIDHUA>b#QW=ieVDb6Nnx|H14kgR_7k%f`Np&|0wAXp&1=a=_qPjHnD?(&~`e=N9EONGb#?R?e%L-jUy>zur8w6Gjkbaa-yYET|X8F373)@5H(`s#GzhFO@{zo16&dXHZX$%q|~7&4u<kEWMDxIW3g-{zD&prat*ogfW46p4<5n;K7LSlni?h49&e^Eg8@i%8?P7<U2z7b37!ru28j9E8$_DDfHX6WImS?!EB(z*U-Nl?ErR9=idMb6Lt0OLH<?<jwL_Kl!x4k7vo0bz-#2DC)0k#<_FLH=bSY3SeAx<vZg~=uv`DgcJ#fxVOShw0=9Z27vKv9OC##{GSP`44!S{lNXogH<J~VG{8g})D?4vq2m$Ajr#>Kw*6?*g9H_2&mBT@(2L7e~OPwW)VxrW{gw<qX-51A(ZQF|(9g5mPqY6Z|Wp(L|YXXRSTN~sghUbmwzIAkjZpJ!)BN}bCfN*mF{8ZskVr*h`{F$oN4qgBMWAi=#qYJBb8Q*({r`QaBP-+r}8oPJ{VgZo}xsRYk`>2F^c{q{|j;LulZf6m!gX#~&K{yzKC^npfj%O9VfzF7Q7BN+R~W6|E3Y9)B~FW-9P%WG4W;7GYKb97|6l8rbsLTL`?oB9uWa}=H;{EEm(FNZbN#*?(#kK;E@x|6i<HlTWUl9p?;-Q|AvTkPF>57pxvetKz}h+XG~8AB3bZt$Tg)8pEuC^Y`|?O0)6&vIX2rbv+PzWOGK50I(BMYP^d9J_U8|Km69Zz#VQh1R~oqc*{PeCypTEE89J%2`6R?vivj<bqlDHq5<gb%LX03tVa;cL@QAhOB~kp51y+r6n<#U(gAL#2Y!WWVi>*XjR73=H)cX4yA+FE;l7xdo8{#y%whVe7YJYeNzBPV=>c<87l|m;{jiD>V*gItY5SKz^QXb&V+ZK-2TMk!uq+>4}CUVIk{vsh=IBpSH%~`6wX>1OyM_b@El3bEi}&rh2ZI7ZZGyLwdaY{MOxIKqmk(S{4@?N?2xT{%*72zgNfMpid;>5G$3@qAxgPHPwJEhVVVVrAr+sPUDs+Dc1Rj#d?<iZHJ$Tx9RhlnNQBFrMA+s;r69VSH?bTzXaWWvm19}t`1*%yGT$vq)OpfR{i{-$&t&)4@*9a4s=MLBO1*gZ{NZ~R!$;$a;ZH5hp4>PaoCxdg*1bW!@X$hV^Y`}eyZsldmHP1F>RrdzPt9#^R;$%yEV07icRzjox98vdP$T%wdw+iI@#XnOwA8Gw{Vd+T#7GUCx4r8s&Qc|~H2&7?*~dQCn5%ooRyWr}2mry>_kX$axkrvPf`@Ooer@LC2P(m%mGMtM^PgKP!Gr(0@9Cc`&NqS=D__6yhqFtK;H{~h;IDs}ZthE0fB(hrZdEHSp~Nn(?k{Yv9^E*E@)-}Qa}3cXMEg3G_rghr@G_Botf@Gcekv~9xdIgjelDd;i1r<g<4CM<k7RKc?^8^>>QO|GBU+auV?Rk*D}ba;50#W&JEWILE=5Yh<-(#h4^owHCE(Im4a($Y`ct<62jG+<G1&Xhk<%|+_;4c_fBoMJ2WD?<0H%XWw|?d;FHd~563lGAH1+Fe?rH@0U3%Ylu0Ox39zy9(AB*WSkb}*p=<diifUwU!6a8KVgSUxNn1f0FIzWF%mZQ1P)Z9|rI#>9qCf{<>qKsF2g5NLN>RfY?adiiJE6JZ}UfFPLDM^{>)mMN0g68f&zlqU><kFVr!cJMK;2V5cZ-t><gOkO6j+JU9uAqiPfhasOuJT}(dQ-EAU3sQniMYRb$GbQ$9fCP7-eIJ&V`P%+l8aMj0Eu1tw<OF0d#t}~bviJsRBguiB-4=jGPa8gS5~Dt?#SiXH9*&np%byTU+eD#=?p@NWruR<>bm5IsyskOhS`sV;hQ93fI?*A*@?N>gPVhwBk`8&I6|>3#htrMYnwL943*&m%}8eq)tJKcOxem$#uywP60Y6)bmwv0mo6a6^tqGvVn!{<-x+^K%bjtC5o_EFQTsJ#CX>2W6I8%!utp#na^Zi74qy}bEdom4vm@@j`v2@)Nr<)Wv%sWi@9&<_&bre9#3<c*?va}9B%&t}J%(r>(H^1;PP?AuR|KtX?j5PK9LnloxiPE#NuLvFJ#6hF|IwgMWe99KJ<m*4KZ@vaM3)d<M6{ac=mNfl@^gd;an6{Xk7+KANNi)y`RHRK<FhvgB%GJ$QWvgEo9TB!ZqTORTDvx#m&HG#MN+L8dB=&JFjktafgfo3o&sSeQN@dfH??NW#H<8QUU%Z1r9U67h{&~Z^$o9_|G_64?K>Xk>KT#+?PkPsZ=$3(Tn5J6L5gHWaRu~%TlhqwIpq}#hf;H1WHCU8M-SaOM+3o5bAPDKiKZuuH-C{=G~%gFH|}a;7OKhrmWB0<mw9vKG!u)nUR>U&ZEc{$v_4XQc<c0$JI+3E@I-y&o~6ZwbN6qrpP8?hYA5eMR^8sNyNd_IdSQF1KD>GG@Eykw&)3dm8z84U<$*#kvU=M&ED>GKtjm4;rkKV>nL$y|BW4(vM*@wJxh@50f~j2UXYZDkpUIFHk|F;G!Z8l<')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_get_row(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
