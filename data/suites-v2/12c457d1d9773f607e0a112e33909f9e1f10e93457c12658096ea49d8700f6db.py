
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import comb_sort as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~$WXN(p_7{_;yqa4Qx2zqk#CRJLv<L=;;CQ^b}h#VlGg7oHylqeeM?Sl$N<%7Y*Xl$`0D%dqvOceWvGepHUYAje{)OhZHUUqh8c4l^F7vh&6@A2;cnb~KadFGj!w_%m%dHtF+_`yH3n+Bi^t%2S^2Vh$GEhz$;0PN3Vpjm(kf{lJaxA0Ng4mgwBVDgqgDNq8mh}(cwI-kqSfWhGx<TP#ry(DFc)_)5=(r<$&=%>No^homn2TQ}&+XANp=oV=YoRP56>Cuf9^jJmb?(~}Dvj@@YxqlC*jc@HAS+G$KoCUx=qyp%ecmwb7{*lz%SGn#7^fq|g>BU~*<AU<OB`4mdGtdR-3UrHGfm0|xQReoZ_{2QI%r^({2<a0(OnQXR70?U7Fp{&w=NNbk7=?nXxR>aGz^!yg;2gR-cu!g%yciuFbdL57Y|=J;PRIxbne+z+00V(@fI$GpiwpsV0>k81V_l7UiPxmfg#J>52W^=uBg4hltOTm!tujNUVc5~`06I-a0AqovKz$fhOhKx7pw<Ajz(`;ePzRiwh(l*(j<%YH|5FHBRlMR`G6ukFl5xOzeSawn#S-2RMHl4$PDoXVbA!#%Z}=Q#)054IiNGXaGB730t2+0@Cz^|nOie_p#al*(>axqy=SLLnia^gO)4gjHf#$%?CNs90KCq4R*}yuB$t8xiOLR8OqiZSSt(J;%DMHM%E{9fZ-<(FHTv{oHSPrei>*jPfN*8A?GDYr)<O(I7$s4p(korVhrI{Q=XLQW0C9^!KZiw~V*lDMS6)`LYqc*|HIXRmJGRM<aS+P<pR$t8nt^lqCu1fexn=r+a$?4(r7R2WZdBx>nVI&HxX;k(evMl46s}}-`fW^QPU@5Q+SPrZJRsz^9kky{es-en*7ORF)mY&13OPxgyOV^6o#Io3C5$dEMYdks18}|wUuHH+m1=a!Ufelt3(-zN8SwGcd(STc22&y=7k-64ybR0M2RKIN$WV#hTstqhAMh>kQoqZIBYIUtTD|lP2JlFgqB_S9fHv^l1&A=95E3ggN4(tGS0=t0Sz#h3L8RvDu33&}D#@{7q<?(mc^7fmD|HDcOd0SY+_lEpAatm-Pa2v1}*azJ1nKMzL5Km;HJAgZZyMX-(@0i`J+so(CI@iA$GoeoFkR9k4#aP>Bhr2ae<NHgVlL}K7Hh{a9902Zd^#3VciCSg%Axmm`43K-{Jt@oC6E?H+SRwZT_s9FhPCxb4MxyXw=SvR&4+0MX4+D=R#@zNmMA~lW(28ed+&%L9#oi=x;bXw#z!P3dy=(Tiw%$#b@m6u>Ew8fduvWX&&eW~9?D+gi;3?o~;2>}acm{YDcn)|Tcma43cnNqJc*T>~8_Y^tu5od4ncy1oD)+@}!0W&pz?+_Ot}ychLf_FUF$(zDD_2+13OUS2;B5yhVpLb952`94a%jc&*@EGIgwM6)9pGKy2=E^8KJWqXA@C9KG4P3}-vvplakR1FDcN0NTs2k2k?pE!snwl5^8`eDDCBh}1!>SIEd44v$i}Y<MUI^`D+v~4*OH_0_FIIWR@SOg!O9;dp8=l(UjWB|FM+RsuRS?CX%D!fgD}hIT=pC0VkWPF^or7=dT`c~?||<O?X!fQ@kHB2YuxXMkrTf(h;}_c0zUyi1HS;rfnPo4iXX*=_LMXVr))CkU6M2}Yjjn5x|aN*erxk32OkZ?y-d28{OMWb+5*H={&=%4I`Y^5__qJZ(Hl)j<#~3Z>Si(gFVF~hfg$1pML-jv*mpan)nA`Fi%By>+md@!KC-xF)5(l?#j5%$s>qxb>H9cs{$*AC@4nqWPMe8aVw_8XRzO+Y>&0QG<sSs_FGy>M+5l~Rd0nd(yP(~raA(9`B%1-!4n1k_OS_(wYEgSCC!Ot`JX4Cej&?8^=9HzFlqbfhmPeBN)ekp7I>7A}Ku4ex&>83gbOpKr-GLrJPhY?GOS^OPMS2cxdKFg0VLsB!Yasou!CU}klWERtOgnCNzR?#0*bnFr3;+iDvOUEQi3+z^%*G&y1_MKYp};U-uIVw)U6(a3B*S5}5~u=30M$SZP@7m^EDuy-S;|F5MxoU@U&{GePh_HL$c&!{<D-Ewz*t}$FdjG`m;hV=OavwYlYuFTv6FsT75%)5jonm;E(E3l7XcS1GD{JUN$vfUIr}>sAeW*i)0H`nZ5Wk_&Nj!v0J#h;%mC_vnZPVyHgGvG2bc@Yi}$3BE=8DE5c7(3DvXL*xtA`pSY+jFTH~*6r29na=RM8}vHFr6X}%axEdwXTiWs|5*k-&HWnp_Y!f_$62v`g(0hR*GfaSmnU?s3h&QtQuuFFDOh>4S8#d6J#-0XgGVrf8()81i7*&IQM3UVzRz6Q7sSPQHJ)&m>#l@jg3-Dh0rV=JXxFJ13jSs*tgdJ(xU{gg?6`<JdIH=>I-slDKIzkM{PR<T!;Lf2`Flfw$x1fOj7r6{DMLy=?A)WCYM)eoE8hELmp9l%at7qA=HgLeM|C*QXk')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_comb_sort(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
