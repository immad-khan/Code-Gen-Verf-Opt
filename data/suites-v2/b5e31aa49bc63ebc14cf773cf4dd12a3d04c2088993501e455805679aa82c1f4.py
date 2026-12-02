
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import average_tuple as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02!UyK%46`yau`M%x4LO*fYQY82->@F<q>K1B1E#09|64aXQ14&zaAX>ZjftC#Zd#Tx0qc8PAB5I9Bd1xzJ6JKmKzU&vHNli2{sU{$r5EDbk^nu#4QbcjiIrrRq=FXk@X7>9aU6R?uow@g(bME=`yXW4$@Ey<dChKQwlfh&VuS)(C`TU57;9U@J26`GEd*M}sS|5alIe2V?N1Iw}Kx5}RJc8tL6dv;){4CrX64BnT2=Akc2=|1C6d(0yHOvE#_&+yp+(;T=i1^Kfj+)4CGyo01NgCqw_(i-7FM;7`4a`|LbAFho+SO6ST0K<|KMGw&_z{1Z#F$Fth<^=_8DCLJ>yA1I3XiYDs}NgBRl_g>a=AS%a_gj;{&QbY#KjYeXdPF4)D!+uph0-th7!jA1L3a2;~Gf_U7|M6LlVBU2tU_mm0)cabwW$%lV*U)NuLxnL39fy!^QOD8}JP%{HU)v_l8(sLz>SZejUXBW5R9x%jEm`$G4+q-UfZ(tG_nX`=s>;!2Mo${3($pK9M{~GsyOir$R-1lQnaiTYji#^y7D6fVITuzkyyy{7-@`lbYuv__MyFh;d;~C^d`_E9)84c3!83eee<#63tQr=s8A<*pN1-M74_8!NdoQvdvU^vqbk<vqT5ranRDen1wY_Lj_k-c1<c<+r05`!Cin>h0cvWrraDIEke5lM~hZbD>|t5wrHEz&CNHnn}0~G3&a!}szv(f!OgvVH&0X-ZKd%hm|NvkWJI_O=u}2wiBoAtjSDfO+K-TpqycSb3I<-LfwgS$f0G8usBkN0wBxYVXupRhe^tA0KxTRw8o+?!H()B?Z9uGWZ$vEogdTj%=zyfda1E}Oo#t(l2(%Rc6Iu^isvpsFDbW^;_cbU!!W?Fz)Ox>W);s<g(AwIP&X|#=9o8nM_gSGEm=9kV8LT|U4ICzG12wb(c1Gmr+zs{}8tzUS?yPqd{zpUmNypW~7}l_AWyh<t{Bb}+;M|{L29myDGNhr~EvY;frWI=ObQm_l&peV=3|J5d45cE2^-4HvF<}Bft{_-k{C9YqBiq>p!`=grLmozDT)aoTv@sr3aeeWAEkeVNA!wGMj^tH~HAK3aU?Xq~PQp;wzp|u=e=HecRLd;SJ&-#$IvoXzCQX1|uT3Kwg~!wIet?n@*bs3!sfWWs#(}e@nZD663rot_$b=5|Gu(2w(9^UYx5doi)XA$MttXgLgo*~SgaHYh8o7zDfL%9)Mp#)_7(jTOJ{!!*DiNE~x=@kB*hKOLTG^}c00fnMk<Lmf`_8qtAe&&;(&DF=2!mMCI?n49V=qc)G4{iZ`$bQsU1{~3SmzouZDC@}MxvUJ#J-K01{NpChl+R6_n4FDIp#w;#QHEDT9UbP!bvivmRdzKGn<Sx0@OOSS0k?L1^P2w%YoMml!~@A#bV{mM358nxD%Q+ItDKx@;*hqh5)x9#u4ByV|GG~#~$ivkWE82lCCJk0U8qAHJ&1R5774!{Q%Gp5&apUpGc3q@Nu<33v)(#D}*Nv=z55wuTiK)tO{;O!C~1-{Vk3G!#ZVkOiZ`ZoLYS`yfgR-tJ2<kWy!Lt8jhR%T0_6=L=}XbsG6=sC75Uy$4-iPik)hNVR@36%>I%ro7~jMWw|)Z<n@vv^3R!ka(T(58if>>4A|*gQp?)Cu%oLSuh$uTZM@%wGy=1P#z+%`)n<yxfuLRxzXkNa*ohGereY^sZ<~oNOpJA`*tte)AcJkQ3B`m1%pXGJ@E#@Uu}>&s?ufvc4h51H8>W_EJve<j9?7dUn)mdBY{OcGLc)X(E0@$Q*U3hA898{NhqGv~Zc7$a70LxW1z{#a8^%=orq~o*f~=q*!QX(!u=|=0ehTh%6rnRN8;f7;!g-D(*J7|!hOl;YIIwcIUKZyfuXYe>ztrw{i4EZrf1`*YCf0@es}XM7$i!wQM$K1Sxow<@ZA?s>uXb|VG!q|G#KKG{-C1uHN152l1n=W&C0$}LEJHZcKVioz=|B7!7t&7Z^i`oiB~)<Y8)~Ez-&Mr7&v46&<*GY@)j&ABsKld{yiJrNuQ+NuD=qxs;6H!LLYUD>FM|Z&Lk3WeFkQ8fl@%ME<@?XU&t#~G>2UrJzlWb04c_{IT)X304xG)bsDWtsTK^S5^Jfc)`?LboQa4<SijOK*(A74)C)C6PWj1%zfSjn^9wvhGCiq+FJG1@E3`%PG#qkTT9KW!<G=KQi*x^%;&UJ_wdrwC%R8JK+h1RoUq`#24s>Qjg#rt5c(KY(JDU_XMaLA<jAd`W*mop2KmX615JJ|cxDvi5Lq002H2tY(O(mB*c7{r&0-SXzPT3373*z&_%!T_Wy#m;iI&An`Yx~e^6Z%AbUeZVVGFQ@Ix9%g?x?;3Y@EJRs=-Bqm-+}y_Nbl$K(q)|^l%*2DC1-}a2+4f$ivnsRb*oNYD%!)W_-kd&Mb#C9(xn=QUT-WM4xrs7es~=)kQ(7zKSCk*`4Cf!iA9;>Zyp10e!NP*-zJcl`V7n|T*c)y?uNaJV(dZd?eAQZ_yTdG@D>ep<_XU^>6~3c4?Xw1A^zjfR=TwAXO`CzvXh*f|FhIu%^r)4%=pFu{?KHn)Qv9t*qM0wG73iv$&TcJH{z~uM5xplS-tzJ)B&ox?B{L506nie!4Ko5*$Ha&TD!IGWg7O$**+#UO(^XcT_J!rEPJKGg7%Xv|L2B>yOv5)}EI)pgsfG($4zfyn*{wkd1-%GBP!y<z4uaysb$!$<Z)-^R6jwGVA^XPf3a@N5O2Edzf{jRZ?`KtwC|8ZJOq;|i<e7Xyv6(8P1&%gAtoG(@#PdOBep#Oxa>P!c1+CR>W-n3*|1mz>U-Z5yKo5H4v+PR4x-8SoHA@0~q8wkYHse4N7T<oQ9fvSZ4bL`<!Fw!SmaJ;J(0i4F2MP!%jd4J?t2{XckKOpQRothlvYRh1Vs#=VTjv=?w4ddcQ>Mbe2SQ5J%BPLw7`)eOy5huY+a~OND)OH)BmClQu3gEE%aeRGx7*Y$O&LR<{vnkF)K3DvNU}W-^b1742=q^gJ}bU?3Fx0%-;)`SV_hP1G|2S{T(DbKpP=KZdplNr!Y@QpsWU&ZlPPzyU%j+LGkKhq^!euo&24pL#+Qt|jZAD7l2}_}-)xE1w#8VyS_rE(yJ;37Y>ZuaT%2=NJrv0~B_X5Qse}q=*mrm3?>HS*=yYI0s$ccl<R5)4jA*Y2qkYPY?uyv4$L%sxaC6I~qV{u`r+%2%<kQ^pxMrp#3NQSq-zc4UyslvlbA5+>(6gXx(Rb;fRvA6l?S^LV2)z{LL@KC-S%OnRV8zpS-JZAjsGcHX|BmY4&qU^^-myhUK|GwP0ODo7Ag?7z-PE&*L!NYuCO{$sb;A{?`w^`NvjCwUy--uogAo8W^an8z9}lRdKQ|W^FTJ=AinrDnj;WHOqf4q%=ZKJ%Zr@^zu6X;l!+*_?y?yJ*39@=O<u;~lmvjTot*pzGNENY8m{~pyqBGFETeOaTsT0zb+|*N@D0QkWrPv|&@7hq|Sb48xo#Olw6SK;D-qN>2bp@y7eT|6}$Hn(Gf=r9KuTdaW-?cz<zn;0tqj!#jX7^?f)z5o9E4pt$RsQ^|2HS6n&1Lov1v(bqyF6=@KrI_h{jYM-yX$H9+~@Veb-U!K%zGvGAJcaSNj_KcR&R}rjTgAo3T`oWz2HdmUldFdaaB~o=yxFYmhJ<rMTgZb9Jce3V}DltZ+<deq&t0tE$Oa~BBpHIQR-r3UEr$ARpFN~@iw!ug)54Ty1Eq-dng&YJBvc%;xHEyHwdI~Gpe-R3b15m_lLH{=^P+#Oq<BHlG~om++N(ZV4IS=7eOI(mMlT=;;W51uAgzF75w>EJ-!3JHhcTbX)=W#eIBz_JH$$^-xb}*^A7PGPuc}ubCVz-I#b9fe-(IvuL8IED)7vaGG;trnW-s4-WppDzr?TJYuBsHL1oEs)NqBPKE$M(b^*^lvOK~awr!@{p+J|TkDgBk0_SxL^*`6C<>0%uWYSBarJI(TC2u%46gd)JdiwIFmxEJnal`pnXP!O%*zeXmt~&SQLUf~Oto*4<+@Ge<`o3^}{r11S>K$lvS{)7NfArfoHhk;Ms6Zd-kjLwPD+{>Y|GKAJ5wkCU;#12hWr*$9<qQTDh=4166^^oe!@jHJknVW_eVYz@66pGWnV$c~')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_average_tuple(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
