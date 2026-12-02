
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import is_num_decagonal as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$|G#2~bl<7!ElIR{{xyI|K-4I06E4DwmwfAqW`4eaWja2|+oHFe<dtu}(cYm6i^8Rn)19_gL!%t+m?9p`wncZE=iNp;QO)fM#i*ykuYAo7pAv@BaV(`+fhh+*6Q9Bu~mcJ@p?I1x$A8DIS&3!E_iaF;Y*6LT^rjM8%krBtSK){+i2X<_Ebx`+xa5fkfs%C+A!j(<M~(uf6WyFg#0o^*^i}tsDuH(A2-GWL`dB8~OWF=FSC^f{F1&0(=|uYRI0S?#Jt6v5HlO60m;Ck!^6K^1`CttZ0Ysiowz+rqA6>vO^b?Td*k_x&ub*gaKr4$_^VdgiD##ZTDl67LjO0U3_Jzt+CkmfgLBWD^p_er6@)7T<~=Ve;Yte*;elUpDy@lBE$0eX$&%#zj0AM-GjZW{!-b`nQ5B3t$N}5o9qV4L}cguQqrvMbZk|gnNf}*B1mJ@+PFJRiYCOZK}-B9?DRBsXPRc3c6zr_y~(|`n|ZUkKwQFMrXI8%@f%?tiQQDR*D9Oho;MK2<v~8TYwCh;UPF<>*n3)<V%(!!cO1sqk2D%y{!!e*7o}I-CWD4>aYmxi*oZd1=sFi0Dl%ZxK$}f)yZxG|0`WP!UlYt%$g@Ta2~hnT_V8%oDVeS0YOu8;Qy53PsXG$%U^am$#WIeZ8+^c59D#qX$^~3;$Xx3d@8MhcfZ>$GxNaG|wm4^l?pqAPG3iC0X&hmd*C)xR^$cAIVzLE}tDC_)1y_9fO4_X=T|}1naiy5$f`Z`!=|S`GO(0vmTO$vbY2=`a54N9WYauWVN2#THZ1p?qx!CXrg_QjrZlocWXk|z>6H^4(%0NeJ$>FekIi{9ap&B!FR`pm7RT5Z6GPFE<2XnJTJw{9I<lVmQY5au*+zi3o^yZJ%*7N(=6A{hHlMw{m=)t)MMC8I_mXZYyKIiDiaS>60tEmFD^W-gji)!`gaC?~18vovT)P>*{)37e!W=+9X!T7pCk4`zhE^-WwiBB6|8ywWE&8}d>D+^2nS);t1E*_G4VVOLR+Hr|`FuzB`&a8iAI2S?7*^$}IQ}PnTJF^ICzzetr#79Rids7j<xIN)CM{GsV4W7fg_lqTtapfnM%0q<=M&bajuF4Hu%E1z+254mfr~#K2SJIx<b_C9F4&i6O2^5_^+K**tV01o#bG$OoDXJ@`A)A&iE9~Ln=eSA)jGt-H@{$5$4Z8n*v+pB1>3`CPr8??fBCzI>u4Qc#>|1x`RF%rXL^)W}lz79Lps#%l>k8A8n4*d&!r%pkHQVh8bl<^PgPfkI;1su2C~LOZ9MIj@-om;dlbp$yBLrFbA&%Vrx^>%NpC?xL^XD~o@OQ1*;{U>xz~_J9X#2$>Kc_`DB#<yGq8{;Y>5kMla0c&Ek1S+QP-#I?%|2s-?0*TLTeePU99|`I`NDoIQCN+CE@FY^Gd1#&l?S%YE(go6YcV~+1W4@3TG4S6uAb$A534PLT)o>3$>xu<@T;dP7g$@b)Uvh_#{Rh1#k!`Y0TI`z!tii&0_-PX48kJY_%~Li`Nxp%2X9+O@KTt9vA?4p3~$6bs^)T1rDDBq?5S|Jfy(ZhIw`s=YYwzDXwj|v8a~%rz1S!9X|!j$a|I%Tb0=ZlLiM83e<FX%wN3sk5?>dgp*=Utwo!`dxiRRQE}4764fEcoqWc4l+E&f&pY`Du%s$h&Uv@aYB`zj=gLp`)gMCmm5iU=Q{S7etU-4A&!E3rW(^U=`Tr+(35gRm$>ytk(^TtN87%XQtYn}5K94Twb?UF5}{>$UN_EFE*_2c)15MXV&AEqD1qL_(=-R_$;u~`q_rp=ti8M8K%2@9FXj0r(355u_Dh4ic#MdIqV%338y9rJX*N%~=3RxX#?E!`78mHk%krO3tSgaIz3)Xwiau(eRr-KEWqds*QT20@*n1fD#Dapv=X3b|W+sKB1fT`Tw0fiu{MJjQr}EJAT!9o^x9`F{hnR8<xUv-1?%X?d(|QCBqIGoiD=G7q!+B)VI=_z?S|#%|;Yx;E|^*R&n(*|%Y2&KF-?nY?_o;Hfjs<uV-~8C3!>K9+*1tWH4EWu}EZcrj_cEy0UvAXY#8TI#};-qe%2d)QsrH*&?cLOX`O*B=IL%Fi+gSfj!93?RJ9IH2}%4!3xj6G1(D1v5@7AV-cXMz|LQbxV~oxA7Sd0|@*cfMF&QWjtZUFdtKmPNS?0XV*)AgIReBdoU3DlImLIUOvIxUhSNF1K$H@VEh0J!-^@8<WMjYUm$69#CU0d*2X8vsa2R-dIt4!r+tzAZOteYf(?^S7`u*O>QtW>|1U#}diw')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_is_num_decagonal(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
