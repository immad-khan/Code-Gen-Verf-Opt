
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import tuple_to_int as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?ScU)7~9#29R5E2p+f`PD<6%Yt31j0xH1Q}rj2!d<~1j61k{nR?D)wXIytsPHWtv=gI6|~yds(gHoTJ3tRRS^}n(yFzNYWpfYastV{mjoide{S+S=bm$a=QqB;aW2-OP$)06i)ipOs`(kkXdY&oN9V*NPCtv)jNvp7{KP|f5)GYgAWr-=m}_PUnpqwOHVc+%R*W(xwpKE}$|XQ{zBn;9x^`m4sBmIL*;jEn3^Mz(X0}c9FxRYonYlS!KYLrVGYa*!4UNRlBBB5}u097PL&*|BS@2K}0j076WUHqv;F0t9wSlZq^=b!RLqd?N{D$}y3}V-9{_mB2E4DUAYq#km)ksDhUy7gDRU?TL^(*CjvT{4Yo+s+F6Pjx-2W%t@lux@KR9s4SY`vA(D@ldO0IV8UpOBu-!PNp{3`#tmBvd3o@VH#Jzg*9kf36aV&XA5PPSLF?%Vmh&7zOVx_O0G;1&BV{t?q8+j%wHp*o{$etLUw8R%=QMzjb%^L(0H{jnUD?DHe$H);rYH@&c*h;wiD6$oYe@gOofaRHwN9wy^vxl!~k+^B!khY2n*h#qQt+%i3F{!FEk<@}-d!=$Y~0^Tf99I5u;*c8~-H`e^<k;bl(FXtkqa+8ZjGb|Bu*`ho11;tt<U`CGz%$x<X1)(o;fOS(kLWeWn=aWjYr?#JLtpH*9&S3QKyA9???eo5s!_0uc>YodJN!nW43PQ1YPi9J)uC%&ul7Iwt_w}>Bhy<CDHiMC1mUC%ZaxWcno8d+~?q7!Yq)h+p_Faec!T^?n(Th!)4<c=}q6%aQtpCTiDJwA|}PqpRjU?-wxb}IdH#4Hf$1j)(B;5cr~{F7a?=wjOU&9^PG%b&P+&wF-}!d(~$bzD7MGH7uFg^L%aM@J4=o{IiXCXBmHJ{x(NILN76Jd<DOybNyRfbDt*-;y%~q4;4`UE8JH)&Mv8{;+@|PXZAtOXK<`PU?G0TGc|Vc>(@j=!m5u;6f-_h1Zf&40-^yB9n;LtwF=YqJk1L9nmm%q$z6@iKDE^Bu|@!&jkHQ*T>FcfQVU`JyHSTS@dJ>nbH?K*Eim;coelNltSO<{t3;jvOlWX{A~Uqy-#5v0U+}UUN2(YGufLVtb$mhEg<g^lDKk@_^O-vPLUK5hU%`~)o`S4n}3`69qcf7ufo^bvuJ~?g?a%8VGo2M5P?3mhI$hi8x?6LI6q@i2yN-a0VN=3(+vN6a`-uf&43Ae*wH6bEb)lzOX8yCl0A-Pw8*dlW<Oz&_(bFzCuKmG*IA+RYas>6{7ESDC#N$%V{`=~nMED6DRs;%toWDp?<pa1$=%V#5lo46S+d-Z-uSWATOsb=ZDRd5wG4x7Ko|7EKfvR=p0<ongB(!E>;b4q^G~@n>!&bNPXI_h+|qb(5(1mHfP9?iZaK_coHpi0DZ!dON_EU|Pj2BIm6|CUJdTx(I}J$>=4@*{7KNS#Q29o`qs>x!afz<+ZCJl?%<7IeYJ3f3DUg!`s~wg76o!~ZXa~Fp;Aa<WEiM&<L%XDgSRk-&Dn|i2P-!;U(GwNH<R$x-m_fD&z-AnM%%`w1Wz?x8qTW9~exc1)jB&+GbCbEKMRGOCJMIO-vi9RmF0r>PPM1)m1DqgfZcR4HfLic#cSl1jApp+;WK8W-^7`_TB8L0cniLs((RcW5nR}8S;*X2V1vx!QwFguote%8d8%g1`wjToJ$q?3Xqja-Ltek6xU>|<dW|z-4fe+&t>u^I4{Xk}J1VYoW_^XRLL_qlCKa2~CjY)VVbA`mdz*snhYX&Ukk>#Xb7qneK&OlTl|5}Sa)Ih3$4%Fo7RGLcT{aSW+1N884m)1W31lV+Z?tGEp0Da#CIn9KvG#IuHp$>3;Ne3ANZl5$3&fBb5FW8kWimY&72?0+n)My@vxNK0QaQTuZ<$K5XQSp`dhRzVqH}1Xk^WGM;o^(XE1gj8C2>H4MR3x^~mvR`1PL>vVnXf5Zl^*=<GI8E-W)1Or^PiKAX|+a~7^!XwtxD=#8}edFgkZ4AC+E}PX8a=Wy_7Z?!*>`BL5eP&+O@HtQbjOm6q;E;0;5>U3V<2~8W~yOBm!&o%<F9l;NGA4cf#Hg?UWOEI5a|au-a^9)m10_C^#0)S>$cI)pA;GhBH(?nOa;SW>ri;?xYLR_lkH~SmAq&b{i*Zyl-aOuAXL_Zq?1w*PAwYFZa8<@b8K$xgQaWG)THZtC?1Hk#&~iTevTzHh3wwkK!g=PufrzSp1D(i#Y-SbT|m}BXdAZaNi*8I3FFv{1E%cLWpXxMl)hCq0%%C4s_WEgfu*k%VS<LhiVnPF|B&k<^>wmxq_$pyuDx@ndU`KDwo+I?ExWv-Ym84xUFc(`*tJD8ERXI;UW&BHDL{_iS72BwV{1PPW%qFp=Jp9r|dipYlfIliN|<?V1b%U5E|tPQPp=@tkPxGn@iEi0uYhsKzzp>kb9GtRC_i)PHgtPwm|K9583~K*r;)ju$l@MO;>{iiZfY{c^BQr%9j?G$g@#lNLw^g;u$Ji&RY~N{vw;`Y)RVa*Wk^ry^LFy#V&_n*Utvik14)JZ_b>ZOg0&atZIvhHQC{Hr_1g$BhpHe6utsnNBCdC{g(8qU!AFtT)|*Wx&RAI-Z`VnR{yuEAxJQXE&`lUx*pNFhoau8ENI-|YVVaDdslQYFTX0jWL#KAFIH_1E@(SSFphz`-Wo7VZo<fP3^Y)l8>yV(3{nAcOTET^x%+O1A;p9AO|tDSJ7a#J=XO~&?ahAMyQBw?v`nMT8eo}yq_a+6P)aI#r?(~u&zZ6zKKu`(8Jr^^n{t1xKhm_FYuj0b-y_Hi`8f8X=jn`^nuGM+j)#>=oixY!8F%<^imdV$*tK;ew#Q`L@GOv6HCv&KM%kIdsy4Q29AGFZIm@l|Vfh-nQyKU3>czpBSm8A})Wh{wsFc}IP$t`);do%s=C;J$v@MYK)E`mDi&(SS+)V8qlk7*)p5<(PDYrWfLn9Hzaj!*2Fbvoa!BGBb9H(aYFvJ!rHXzG8Z<30vhiz`iYMOBIE*S;kq=f5D?U{ti<<?=HM;EbLhuxf%*Z3?RiCgN^OHE_0vs&GLVn%nGT@91@TQuLYz&-2BSsRF8t?lzP)Pi2f>ZcB6?6d5O>7PHc#4G)KWJ3+DEiHwxX1~6))CVO!yr4;v+VxI6$G;*W@IrX*qzK{VV@6XZCqS-{u2yw&_stI}D_})0+(|u`&Zxda?z2pdxX<P_ci9GthpOm{e-WH4CVRb%<H){MtzFpf*IV|!|L>N@!WK+%h|-4y$Q5l^46kV$sonZ$X<mUXGHhW@4y^DfOGW8QhV<<GG3&iS?68#<C(<hI{;)YO9*A8>+~g5}jJ7D$$?10uAnyPu`=ouMsHe7h?Mj&z|EFcJrm+d<nW5)7V-+W|c4yavthKGTq*sg1g}>sJ!o8Wq;N<x)F#E}>In5h|5Rsw$U29>QByqI+L;vfMg$is-a5rIEetFAS+m!&w1>R?5q)eCQ#vI7)48i1l!h~x8+o_n%_mLbgxa@tH{zcM(nh^*7;sq7+82@b##sAtJ;Tj#_fnA0Bt&?mTb|ZSCCZM<4u71$vh+8{#VRAtW!Dha4x#vOd`NF3*j}!kBj<GuwxIS4Qr65V^71U%Tf)r$$FAP$z^$b?-w}Qx9p9$$R3{CCU7b2x@GD9HM>~~+V*CuhQw%AqLOW5w%ne3=|6VL5glP-6=p7|cKn1x;wYW^w9?I72LIG96dPpB(7wNY1N9PIM)CWp|Sf!O5rWgZarXX$mp<!^=3Wo&-2lG}NYTs&PB&b>=gT~~_5Gx*r-fM^`@m{X8P>^Hlb`Ak(JZZ5ikD~b+?akZKd$FB<>cMfgXLMLETN>+t6HeU;fc78pJ*7a@u9=bW@he%U1Ilai|mcMB`a8vnPdIA%DPSEP}a_bRQqoZR;qffRUo9!h%>MK<I-8EF9;IJqBMa7Q6&jkJB(0q6r^tXD->h?z(tyr+n)B`r$M*o_Vk^fT2)~Kb6KcE&7Mhg!W$E)YrOTt}q$GpXAMjm<w7`>pYS9CC%R<zw9i~^TOI0<m;O!kIMXrB&z0}b!t!s4UJ7xUU4uJ&TS&-HNg!|qUL3Et9ayP_FQZDL#2abJr$<Z5aU_mlsB5BEU!lS)_e8zT2KF)qEaQr@Zf3iVNG1@55n9`0;6{^QUa|MA&w{0YxmM<Cy_2IQE_i1;if$Jt8xWnc`G*|f3xrH*w@e}{Y}c_DQo68#Uo(w8O')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_tuple_to_int(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
