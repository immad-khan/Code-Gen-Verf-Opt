
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import Extract as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1DV%WfP+aCUcgY%i~i6M-V)L!yWv4ko+=<`ELH;t)j;_5cD7n|SS5GG1#i3SRROoPa+-;vwLQIPeaSKX5((%^x6N!d8#FYpSNYr)Or@PC{a-cBZ?lsvp($>Ym)#34-8s>qcYz^L7hBa|{xAO`5taQ6L1+hBEaO0hj?W3t&z+jsY!(CNb1@HSs2G(9*3`MGSP~$h?{|0lfoYPPfXmH{DO0G_&Y|23;~(sXr~!A2o=yY}PRDP~5hzEhgU3?bReA2PDqvMp?Q@qa%#nu*pnknCFn<hGe3I1#25#P4m<;Pi!;|!?2wnwJ?x~61UD$ldeNU4<xO?(L|IhE}t27er<Le{oTgp-NqHGSoXSU)x56n<*ED=sDJ;yw3<FdXZIgEXI1@PyT7@)J{U!p`y1oGQFP_%Ada_HU9a0q89WH!A(??F;bvO-48iMO>q>uX)LI^{stLO&k%^B%O*gmoJ-A6MGxCc~U}X{`sL4G5?sX1}5mn;(u()`sD9q<&w3n$qVxCM{H&cDoJcSbWyg=uuqca`zG)KGD%J-7*Bz$GtsbOYBV$>vP!fN^|I9xPbNUCR2G+2!IIDiGSuJ-}BpG=6T<C%)1q^OFs_MK{mv<X$BnH8Xts2HZNbO34D2>>TGf#d<x7wZ%<z7iutG;hb!oti3#y?y1dGu96MI38||qRrt}e`~myEbFFYU4)%|1i<Mat1l>FC9<gm!|QHiIhFSGWw6^=sVW~xSisHqW@oqYvea^MTyaif1r_HdgS*JYFo8}a$8}i(bCR3^@VxH9PP}O8=we0&p8)V=uJ;D)wc^3@UVAkj3^r83D7?J>!C0ej57yU**D`bSC~*HnzpgztCbsr*gG}GE0G=Zl@sfjgxV|>r*lTaCtq$Up`RrhQuz9t=u{D}mU5ooGD+6r4FC?SZ_Tc?db7Poc`~rX%v7w;F6bL9NRd!nwu=yswjt^omXN0;y)GwuW*GtkApCygLh0I!us^J`f^R%&f66DZB4+|PJKIJ6fQjZ>7TLM>H&azz5ky2p6@ahN^rMztPhFz{U+B~=SWu}O^#FFz=VE95CH|ByJghz&g>+OdTV`DYbR9@_X7Gi{^tZgvz8+L;0FtLfZdY_Z_IVswKc;?Dtm2%CwMbtk%A(Zye@+cN`_vd%;emLkG1v*e5I8=;Y1MoV4OF=F|boaaE=rUWddONdVkwb#w8K?Madym>;TVOK{zFlkxB&D*N-JzCZn*M^j7Q6f=fVXI4mtSGj?07GBiytyOmTv5#vE$^w1K`~%i;9NDtOTwiFGG>5h-MWHPf~e%czZkK^$CP^3An<9QbOc(RoS-pQHCBGL})_Iqp!-6Jp4lSq<CV6B(jxFxv_^6>`TwaLvYQQbIsz3QUL^d9vy?0j~%Aqe~X2oz(=z3MA#zQ&42<{2E$+b;pWYo%Fd{@TDuOf-;Y6Z0f;|62FbBW(2G|zy?AwEo#aHPLhtt0%e4tabqP$u02poLNHgxlkDDr<=Zw#oDxT>?9ZxfqY1vbO7KmqTWleXtB-*8OFp_U_g3O#)VWli!2pO7?_Jjp*Qj@kO5c`L51&J7J;&}{KaQI+l<eR2pJWOLcfd^$K#KN|~+-5rjD^fd0hY20J+tSk;zeF8f{Gt#9=W|J;umFqaXAi$IPV*4JCdDlg;<=+4>3)S!R*L{`uhM6l8Bf=mT(r92e&?KcW>`_4tu7<Ob-&J<S3&OMCINY6f`l@PxMQm=HHs1&vLQ?$mQ~aR3#M#AW=(y7g3ORB7^BD8sZxphN~<`O3(DJ)2GZ7c*B&g#+5}MUt^xQEz_vhCH5mce0q~K9FTR?!z*|Plv7qZ|Kl{Tc+(4+D=qVuGRPLaWRrtn>&79a;$3?qpkxu*Ny-8on@a4wTwPJM2blj@A-Iq74%nMT<Ry81XR(P%7#BH3Mlx_KMn+n4m*uf{}S>B`0<twaU+uB+Y3Vfx;`75lxl2WmW%g!*jtYXUR@CkTmkf|p2Z~%0+#WM6;d;`bHkoTAxi4^mwr6&1VnOuTz+PSkkrIX4#n|tfkH`d>~)VuHs-U+MRka6)C)AR@&@&w!x$whYFQQPf84Py3hCQxH#Ol8!;os2IR*{Dc^_U&m2Cl4(;a~<5lK${S^-2pU&tUbyIiTl;+`vn9DS4hgAOyQIk9!jxvVnA!l<suofc!xg}ko~R<p_y~qSa$F0qLj+LNP|is0Jj+`KFp*K<U$17IMyCFEZvq&zDH<QE`!~+HSxUf#&Cs5eU)<c*r8J6RZUbq;Tb|^*M_<_e+PhRvdk+=Zi`gV(V)%Yvdp(by^D1Y!ey$Wd{woqzB_uh+K4Hq4%{Jhy)*$&#db8{uf8dsj&7INz8<#@&39{^v$kTOWG*9q0^m~sp9R^=i0o@Y)x8xxGX>ibQ@ty?o$$$^$sQeU!koRD4^chx=cUcQ+oki}4&}vM;wv%Ai#ZxmcUH#eE_*J9-Z;){%HIChnLfW!psi=!6J_>lJyx!%<vdn?dRorvRF`m;tsAw}&O|hJ9E2F1K=fzvNwUIdiivEo&jJ=~-DkDs-DZhE#j=_T$huDWRNWAvoJz;FNDWV9+PcE?Gjw<8h4N|%y-;1bomjy`&3t4nc){`K0oPg9F}MTCNE6^128Tq<Bt81R6R#+gYV17|7<zmG;7iKH_el}>3c%L^*Gn#s4C?Z(7xlr4>f>(!d<)>aob+MrTqSl85mA=IDuodxe1yLGMGknzXUtG~(@gF1E+z}g-9*F9SdT$H?9f(gwb@cTTIN(qlJA9c#0;GK3I#pmc3$Bqr5sTaN5X3fH7Ug_#x)TALTk_>@XCi`@I{O5cR$I~qdHu0jC(!(<5@X@WI-jqLgh@5U(%Y%19qpebe6F@DP%DT*%oL^!<;8%gzpojTPMr|Lg~YlbN&{GF-4NTL)|MrNodv^76Ao9lhW5GBqev!R)(xAqLu29TN7Kkxn{+LTxEh>{yQ6(lyPrjd!}Y)-i_?LWsZ_EL2V+*Ku>1^$FGSweof%`H94&BHSTuk?t%BMbKpHAR4AwJM*u$s`wJNV4B!_4Zh=s^zXJHp;QkKax+gCD7dr8u2KO%je;4DHUo=|wzql#YGSiAVBq{4RiR)7AREuSUX<91NPV)Xk&n6f{U|ca%rW-Z_HzI+6)FG*ziV6M$>-}3v')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_Extract(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
