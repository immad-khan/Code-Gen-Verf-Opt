
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import count_list as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1EB&5q<W5KhwRW@nn&;cr&J0w;vv#DNP)95^-mBlT!uv>f)vkA~5L&_?V^G_SxDtT^xnyu$JZoLPx0YKb#PhOtemTuwP1XPk7pyEKx=j_vx&Rb{7AcG6EDB}wwm=xKWK?_REw>>^pJ;&KGVu}YqS;+{&Ts;HVQ4^(oflIK;TsLV=|K%>w-GbpM~1=cERMP6Qm?iuZ#(C&w24%(-ry=j%%4U)1S?UF*5%uf!HO>P8?^PTkI3um<0DF*>gRB;UAy`qYf3f;^@*I~xgYEd3RQ4ue$L1RUHxlidS^)8=<CW?vWRjAb}e-4VO@A3uU_(hex#A{=<4ABBi4$RODAS2RoMqxDfa*Yx==(H9(Eukq%P#;>0$uT5NaSAz2ml8L*G32g6Zc>tB1li2W8zhWv`e-mFYs5p9!kFxc&=1$MXBN2X903A~9cF<gahM9M#CaIA$Q-(Ly_t1?^M_1bwHlnvXN$e>KEL_R!`bayU(XkNH*S1-_s;Rnxt(Q1L)Vnz6#&!=+pAEk)|BEp6xEtiyatV5SIHY4(4zy*!9=G~?G&a;AFD;!(lSl_cdIxOu1Mn2i$GhQ@ZNzXX2>x&+Yzwu6^m00Y8*5P2E+>$D&v;8hJLWR_Ob*Ro={?5l9-F#Zk^zaEEw~z_XWb5#3SnA-54q4Xe*HQK;}m{8^U;xj5Drv=dNUIgy<Z5?vv;S`yO5co&>B(-&C(X^k4!Gj!nS$(M9vt`W}EiZpIjrrk);EXj|v9C1ks91&IjJC7WCR{T1!)54{v;)}tc5745n)_o$uqNY?8P@#}pr5AQu-Fm~=N3IJV=%Jw!J+D;-q8qCU-E_>df-lYjtT~sSdQX3hu^dBJ#cADIK_s`FMee=ob<M)32;P-#;KB0(s%WZcnTXCZsRj>x`<3#tFhy?J41mW07Z0|Nv8m-bUzVhj`|F-<%B02l({QO+Qoc*kFx``)V+p#BE2`uXECMTf->g+*!bBNM;G_C_&5hDy~%=l<|X<;Wb{a33v=U&9EpS2a?-8^A8+_rRzo?E`Rz1zL+)_dq-G^X3s1ID%t#^>G9+2$G=ti|;k#g@2qlVNV^RIODJI(_^8SKq$>%f}yqkA#_u`-E328M6S?1xdERh_Z?Z*I-0>h|;fDv;qj*qLp4SL|~U$Z*`I+?hK;-o#BYdG1Cs8CHBjtW917_D<DzSW&kn%(ReEdDnRXl#3BSpEJA>4fU2P?jCsb4p~j2E3Rl8aJg(?Yepa@(_T_QH;kDI!^<Dy<P-eVA6ha0$XHO8XVUuVF{KsW?6PCUWoWxPSQ0|2?ogR2T4j%KZV0*j@x-XGa=s4>}@KG|0<Ni62;mh!McKFO{AdfKuM1jO21V}7GfW#sMs4)<8a19?@H|rIku*NdVtr?{!fXha6@LEuGD2QIrtKF-?nE-@+o>5&OZ}D5l)-jtuSlqhrJN5`xg5ikuK4JCGfec@UFT>x>;nM|n49V_>n=+As$UtNuGO%R8Y!hdclN9KN_`-DK7FJ((KMay})iUEx%7l64NGwKVATkgcl&gnlKR<;87n*~}6#~?@f@*C7iMFIZqO<#gCTPvj#4rVIkZ59<f;LDrF-$=lB$^nepbZjD3{%jCh^Bk^zD=L|U?v_ItD=*}Lt}_WuOY}~!rLhjN=n|%wG49gr)D@R4amnnL_;hD>Wm~Z$aQj-Z|i{Qfh(YE!l0Zk4p!H$od6vav@)HVzL*%?gL!Q+Aqm44jx^+VCR%*Ns|)gUz*NkpXD3r5_6)#rZvwj_;_lfccI|8^z+ynZ3#E~wf6>l&$`i(g>!2f9JjiO8Jpv)X2A4B__X}{H5FO^X39DN}D16oQWbSH%xFA>jJpfXlg**FAeE@d?q8pVQm<q+l@<U22DP>BJRVc{+PYv6jL9JY74jiLiM<ox&^jmJC?ifAhxV1wvr6i}&4*lB%ijJGmfK-rQ-4K_WiEdE+Sv^JYWIk*3J9C)GovKTA$vp_$4|n?P8a?Jf@+vRk^yu%$|9tXR8!sU$ZO^^KjJJ<(gm(8f-o|n-3J?W|0ycaI8_hlSf3-I9GTF&9p*uc&&zXPgiF-?4uNR>9Kw=RBBo-k+Vi5u)79l`wpFK!KN^f?|XV#}tJfZ0sjZI_BUPCxrNLbXP3fVW0NiTyYj5HnRzR4Ecz{g89tBET@i~R?8zW;LZ=wWeuY`%MAYxpWws;WQIA9($TlPZ2noG<Ypv82>O-Ot_{qX%6zId5`V0`x%)56(@g{e;XxLsu1N{{fYNXc_')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_count_list(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
