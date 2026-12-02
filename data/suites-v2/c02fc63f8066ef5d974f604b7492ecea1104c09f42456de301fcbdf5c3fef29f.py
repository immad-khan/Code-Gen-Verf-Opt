
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import recursive_list_sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1EBONbps6s_)l^JenX{67;%Lt>Jd#ArT3f=I~1WFbLgg2_Tq6yZ@~{B*>P8;L<TZWNOESqb6?6-4}jf{&nrxQGcNNS1zL6NC_Tr6f*O(YLy8SH13+*VV7PrZ;zP*Xyo(Pu*L$s%};HoI64YnF`K%(|_)3O_PXmk<Ts}i2_Dia5=(An~^2cWRLRXC?m7s)@vEL1}+ydGR4Rv_{ne%D_#t@UeCxRTyACLc1F%7pJcy<plBEX2ik@sz_o!J1x~6u#>gy2HYFtxRzk2$Ud%~2VMm{E1#shx^Pr8kCj}znr%9;M1Sw&Z&qaqTQv#8gKoKLb2C*0<LHsaVks!)AI8NrKtB>ZfTR52uW%C(Xz{o<idggH<D+|Zq=B11*V`TX>p*MNhq=<N6N)H;)Q%or?M}TXaY8eG?HgGG{TT~l|t5ObUvZv0dI?GD)CPagK38`z;A8ur1ty(56Aj{S<vR*BljLje}!4}c^3}p5?jwl0+9G>6+BZntAz{ueV4lsrgm;^>I#wg0hfSUqt18^H-E&@%Xao|=0cO7sOAcF-^dM4?*sv{KG?QwmohvaY$onQ2Jj>Iif={5^DGw{1{zqR8v0J#jW30YWj1Qb|Qz++|&Z^rN{>RZdRI#zK59Y-tMJ@Ld^6>XrPm91?Y=p;NDX&MMahCq)6M%SwMfNr^Z`eG{H%Q3ZPp;5+rB_Ot9ACPnFn&D{_FI#c?n6I5NsG+e&$e`EDX+!h}K{3<v0)bZ_?I5^i*T*DUZBZi;wz&#Qco>1o>*}nH;*H{Y<J!)Qd6K=}Uy5CL8A=cEUpHj_N)M)1CoEgpS+(b%3$HwXcek^7-7nvtUwW|HSv+^|<C`w+>vs0Pbok_FTkq+1j$b^pbJ_7}=I9OWH(uU$sN1>p_VFY09-e0Ie|pKqy{8UzJ3qEIy!OI{+jhy+X6G6Iqo+D=9qrCAgZQdJU<tw(iGte#+*aVW0e36NSX7b>`h$;Vlx~>`CIvc<E=a8rc*e}7$&k8a2x7Gzob~-l@NR=T`RQ+cu4$iw5(a%MM8`a*`=}$Kw3Kjt+C0rcPBBmlAC1?Aq*-&+A|2&wGqFcJv;q<x$}~4h)GPb?1l(NPF4ch6f~N2KXp9J<zo`2Rjtm{H;GpyU-f_<yT;$x&#@5duYS24V3p4Mkq!twPa|(~xsTNgjxp84Fy=GZP^eVw~EVSupxg#_(GGx#lse?DjVQaJX75$oYwss6yc4LbJu?H9>=f{dA22Re^YjWH)VgWMfiI#D(S>#|-*A+&&iqm;MwgyQP^(d((*J}HaKmbZF%*5Y+xGX~k{WvujlWokJq40FMeEjlrudn{#>tkJY-HKechV$EsK%l$*-lxb4ifDP!W(S7w5YZl-uG%^-dXH$gwOvXp3mo^RfKC9~qJheF&nluj?IT17g^A`;qgzt40AXUTU}fobfav<C3v;Q<sX;{&58BRywv(J3upvt&xIob<VFr1bxBB6$f#R?SuH%90c#7+YOXNR4kzwS-jU$rGh-{1<OZb$oOdYBQf3~{%(N6;H>qqJkmDr&iO}mNNh^EKPBXwEQqGKe1o8K>Iv209=9*pbdfrS2b<;s=lO@j6@#8Bla%2a+lRrlc=#T&(QoaDMI87IbKF|xmePsUJWe-WMLB+(AHvO`<WGN>X&1fDcqqJZ4j6H=G#NIiUA=y;GZK<g$KoNKAK*mz~Km|CI-Qoh$0M!4jjj5sseqU-Dbh0{4in=X_~z!|ZzJR?EV{eJKFy9bH4(W4|IYctgDzK<BQ<RxcZAr)k7RP#udH{)7Y8Fagkok&JUxc~rznbTsX`v$5&wt&5}AI_s}4C)q2x;YqHXqAJtjcxxTtE!KtWf_nD?&H}Aq|EVzslw}EXuZT1M4%B_F9`Hpk4$*ce%AM6cnLpLg_?G0+NF=j=%%*zG$to<i>h8Zz{ECkt#QzwwPDYxy>X`y(bFE<cS&?X6{7^&Og<~CX=6NG6<yXc=G7cHD;WJtbQzy!6;K5TjVUSvfqt6GvIOxBxR2|~G@ufvWQwUpI!YP)wz}97#0@9RzVPbqGk-SF&p2wIb6<3zokGjCcxnY`_mDMz`fF5j9P0NRfH;==A<@pd%Q#SI?Y)*p`=Mx0zZl8bhU_PkE(Sm~Yc2)^;}5!=Iuf4u960~M-d8hg1CYLxio5ksHMo*8aR37S#y6e?a^ZU|vP)Tx>SYO{|M@uUBTZ8A^}Jb0)ybr%6||VIZ41>_@v=-yA8MiaRZ7&dQFC;dn7>uwNc2K}VcSfW$4(^_w^ggzg_l^|u2H$+Yv7mUMx}hA!S$A;=e4=DdVe6ta`n+~Bu}=d6}Nlht&bA~uh7+zG4}#i-kjrH8>-&k8r+KZO$%jxZRl^m_eOBNhgqDaFE04WPwd(mJQ|%FozpebZ%2)v(o3wCbY(Is*xQu;ifI3BOCcdd{`&_(Is^wUnNiy^psYl=;#_ITP5D{wTH|OSQ~?5gKR_qN#oU4sD4rEd&#~bsb{)SYxRV$679j5Acl1zoGE?8^6fq{K6X8swc~$-q<N#IC5l^?HXK!Jq`Jb%1>33iA<GeS^CjeswX7_ntb!u9u$7@ole+(Ex=nNrXy8dRidx$s~l%L|i%6HAPZ&BaO4%Ax_XYUk7lkCngHa&~Y<iP)^the^`b59#qr3cp)S^67>iER9MEVc0MP+j#iOfG%GH=gr!Ac~1H(|DBQS63Q>PNwWU!#sVa$)&pjU9!!=8EF|{a!!4l)@@q1YOPDZ!>e(pMz(@hrO)EIHQK4EO6I12g&G`{!a<h@I2T|4g|!1~(1^cY|38ni9pe')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_recursive_list_sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
