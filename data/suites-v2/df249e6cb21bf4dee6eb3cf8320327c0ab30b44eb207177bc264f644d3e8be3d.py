
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import pack_consecutive_duplicates as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%01~TZm*w_1^B=(>t%7ncbP$Jan9pI58oKK^74NvlwY1q8Myc==d?cnN0%8nlzF~7Dbd5pD5^uf*MgYXb>e)G=dKl^P!-k7?Rl}U=%i^A|~V^otIrzUFY0W_tfj&+dVF9&FQ+;Rp(Ww&ZBOhIhiEMCCxMG=udBX)a;G^CxeE7MBko-nxe_XgBby}L?fWV0p0AiMI)hEJx(^gdC@fVq_XLWnFmdPGJskz7$=Yq#Pq!;SyDFY=`28V0L>St>S#h21fF8(U{OFzqB$&@L!wWzVMR3OiI1{xML&?==*`09i_j-mJqXYe3|ZEVdawcy4(TTMAf<yB^JohicGK;_s{GsEO^@%U*AI?}M;T1Isv9-I8bIqX<cMxy=6Nj!$!IACDIe8PE~;@Y5EqI8<=AE<3iGK44V$Qu6j+1e31ps4<iG4#SCXlQjyn$>Q}eC^I`eetl=A634RuYvwKUXGpU;OUi1Rw39MD}P0?9RNOtVfzgN>4HW|>MoVCKsqmRV+|Y+VH*t$~!+i5S#3l@{&{HWIxN3|69y5s!>wM8&Hf9HD%bLpF5N$=j$XRC9B5rQ~<h6Js6u?^QkAuam_;r$Aj(2{!?{AW!L%9yOrbM>RHG>fsRBr(B<;<J2%axqZvdFuUgcH=Z0ew{O_lJ9pH5<*C7iqd%&9@M<x7OLX_zKp5KcW)V5l5H%Sz8xgn~j91tVE)oqQH}1Wd_5wE(-BA8UYtmSWq|m0JMroV|U78r%df3?BiQg)@eSKNY1X=d=N-1gBMWQfUnwVV5Z0{?`dKFC?PxablsgBgfE6Jij@EjpnYN$c4TO~QFUT33<p5cMoSnlB7&7azG`YNZkf$mX2w|IUZbfG(J^!s*S<0zR?IdfL54gGn2VlnQeh*(I<S}P@9bp7AJ=ts?aow}uqfNWc@>hYmDM|ze)5gq9!S=#PWH;W7T{pwkebJ&jbY{oa*nC;$-U|kqXf%<@|ux8PRTu8#HEyD<N$UdD}a@qf{GwV%cvZ8AdzfVzhj!lXxs@y21SnD`;jKvU)oX{LfixX-r-<-r6%c}u;3($#{n)=wpiiSqW9Wz8;fEBqAxuYR(i2PRLvo}y)04?GSXx+Bc=qqnFZJwLl8B=lGt|?+yhvW7(vS`o|?W9>PjVJWm1Ia^mc}F0jE{85UanzMM)a_w@kJ}gT)R1>yT+0Y$-S{?WZ8s)Bkk+c%@9%`1Gi8q$>*@V2mkh!*u3L~+fctGrnJKa)rdIRpHpRA-8FJ0y1>kv7DTG^2ToQVZUsm<og!hs~Ey0{3ebYw2+ePD45Z8AT7@01V$*$>aogP4(B(9?}DYJFnmnT@@((QD6fKxX=i8Er!0P-KWai?y^^aY%{&Ek@D*G)J(%4b2P@NCcIB6A?g{YsOjfZ||VG`Sou)xYteJ~xPL^Mh3t1`12LLd-<8hO>OM9>t{COLzsNO@_vR^9yz~<n;?qz>^Taz`mhN`u%EEx07>YFflh7pKZ=RKBZ>~D%lq3m$MA%sX%UlQbbiCi`r5p+&_EQJ$IkJ^YRz3s?#5<67mmjHU!F@EVm@41*qzjh2%!7dS=K7!2J*rT|GV;if@Hk9>sTSErN`6)^1}K9VCW}Ekm|8FxoKK$cHVWMCvKt?T~YS0H8LrvehngMB;vBk~)mhSb}-E1VX%1GtVp-npBv8qk{>Zme#Pidk<Vv2QfyCy+cD@3;#hzYOWg)R_q&k9S;fI(ZrE(r$GXawi9zIoEUT$DiG6A7;vrwN79E%kn~|MN%_%4+r$ZM&FcoFbU(tNSD_%sU<if_Hw_onxe>-a{!xIq{mc>ZF+j6oUK(T58A?Ts*+WzSj+E1Zq(mM*A18|zZyE9SYv$_ZPbDuOE@q`sSV-3=G~_i_pEN#ucRBhB^_C0NdXkvXn!%@&B(i4k8Gt?uvbEI=a2D$0l?{k|dD71X%k1-v`mym)L#_+x3%-uxGA8?B4D{0}OVzHNFkboLX#IkpR#gnoQT@eGs^w>DMoRiW({+L}3kJEbc|D<WmsCUIL`)+_#fdJA-9foe!`!>+OI8gt_3F#z^y+|K&y(1#C!K5PQ1KQ(fD4Q)%$1tl?$uYUTr_PG<(<nNS=HoO-4T^;Mt1~V^sh18<M2lA-IYX~;a?{VW_*%h!#MxS$4;+)bs^d?e#6i3f&zb&p(H?oF<%4z)v$5mL?s`KtIKdc*0&f*eLF@{;ojEWWO=V7(SxaW!hOdOz;_ugn1Z~goFL2H)RhgJZbQR5g>;)ka^K6#t6X+*WMcY##|2n-9kITI)ZqJ6)DEhDKo+HLw-{e2t?ZqXh|<cm>paEo`y?LdKQnKXjO!`)iUz-v8?<kApdSKCSmGH!`jLUH<!aGk=&qDRef<7MPrm#1CyXSjn68KKLUG#q<D`DQ^=j)+m__dg=%<P4rf`=PZTA!vLflnKjzBIe5s-2qxl$Bi`Pfz-o!0nPx-y~h?ava6x>F6#k@<6gegV)gf%H<5?!KB7wHGl6*#{eeHh1u=Bw=2u`8DmexV{pPHY^f&B@9jIZvf)XC*%+pH#`6wiaDNv5HY^n5d~fNCMmM!VR~L0VRwu6xx;ScRSWuBny==THv(3U){<d2$61_ohV<2wCsLETz02QHK{(>F-!Zs)YUk7@;>(X*6>L+h5emrjPD()8YZD;uaKc1HQB^HB7Ni>(lf81^T=+defAGtp;N|}@N+R{#U<kOr{HI`*`m^!bAfrK6^}W?J0=Dh%QOq%j;`aRuRV4{MSmbGdvqQ6m6T3In%V;0&nG&bs0bus@uTfbE;SbJ-L{m68AEv#wx9tP3xhNfQU%9J#*9H3kS<YMZx{PKeWK-*=;Vxnm=QuuM6ST209tG$zfN+a!(mqa)D3TRi{RS1@L|pwwV&)TKHoA<!0{6%;J3cyaN?(xVeiI~MXEzAGisrxS2XUV7;~E-o)xRZ)|CZ$6xj`i9CQm8pNy6FRaXFEdE+BdfZf7;*J@KBP%4I*Yn`&X=2!^J=H}(8R`rEvI_z!?WbKw63?XWspNY}pr3cFflvwcQ0Y#cwXcK(Le9pfsT=jGbWGO@zz-vFT@*kJn5L*d`BwQ8ICDG001g?L#1vFh8CR?U0LrFqoBT60OGLh|A$71g?yeDG=XbP{$Np_HBh=vjcCD@x8}@KNWa<b>j?!U5rFn?f`^&Bbi>M5dfWLazp!eYO}i_L50=Y>0$~vR*P7YRGFppEpJ#>Msx?>ItAbp5XbVV7y;unC-iG9{5_?eV_=QibbVDMXHxFmBL-ENK?WGNB-C13r{Em-jx|zJ0F^<mm~G3z%ypi7WB<%h$+0v*cZLFxN=rNCF=lS!Ci~2T+^EMXvtifa9UDRodoq_<XEi1%I+G;!hR^oA}o54S)N2CGs!sB>dCbl_qAkkuub?HRR(ta+yd$qo-$J?3wxQmlIABfuef!3fCa<8=$A7$;Nz<PS_mf)TmNky^C>AUM!0svtS_R63clU4=3|I&x0WV+;JKa_X+p6dfv4vHbS_L)hl7V6L|}YB@d8%mfWCSG>-<q~F%S0&+H3jM8*_JX8zc1R4mSbf99HjkaHa)R^z2FSD_q=J{#U`tT|ggn*39i+faiXZ2urnvWJqE%9_)LHs*&`#z2FP2<e6UZMf9Avzcs<dE97{astIcr7c(i{vRSW-o!09$@bnUZF0IviMP!w2+zR5<nW#YiG8?-tce3jWc>3B}nDjs9=j@&')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_pack_consecutive_duplicates(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
