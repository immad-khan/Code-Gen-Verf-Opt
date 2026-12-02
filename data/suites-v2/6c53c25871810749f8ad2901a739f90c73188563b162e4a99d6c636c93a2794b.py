
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import expensive_items as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0o_XMh#e6@KsSE=v&<35Zex2vTHWfmMnktI`%lN<gY0;?i^%7!hG10#XzRMF?F4X-ZQNq!<fLL1T$gF_G8{S%Wpk@&Yk?=k5F6H|5T|GjDcT;m0_B-^|?aoO|xM=iYg<Cq@MVfrd#ZLIwXBAP$ql$+<&vvhzx1jmyqSYZgu!qm3MzJ$#t>*Rfw_`Xo(U6^_u&wWNaoIr&3_feQ}xo0gfL9~6%fhsb4GvN(uqw3LEFddFx>Nw}o&NzEcpQfnqc7D{ZPlfzH-*jIDr+>QkrVx~kil!b<JLPH^18fY1VvSi$t$I28P;Hb<%W<<z<_;=vS%yg}k$#oSV@O*<naYKGe^vnn+SztfR39~s8TP^0CXX=H@FsBOj!bL!<T8xZ5!eEV$VG~zy4M?j=f~x_o?t4IoS=q^$vWmtAv^vmmDJiQ3v^Jr2fz~VHFjsW5In3)rU;~LjqeDB)UA$^VX|q5_(u22St!qsnuqpYq5zxyCZ45Mx&~%{93?>H6CYpstw2-q};7J)p<*bZ^oYe*buObIr3A81lt$?;B^lG4Oy_jf>W;Z6P=7nn^@H&#+4rr#*I4g45=5f{@0y_kJpNUhm#-*wFE(;>MkncJH?QD>iBJrI`S{_S_HLgH<n%K;ay%FlWChk~!)8hKI8#Ht$zxDvy)5}ouJzL}_8(Y`<LSR3V-3w@MLT?7zhtU2&2S`H4?`#n+D+*%0D9#QS#C^87#JRg1+p_fKtuSebINT-<L&@Yp;0GH_E+rW)iJPoz@WWOYjab~04YP;AEyKwzBfyUYKgvr?_+C*sJ~qFUQJOXec8n$K?gW}cXfDvvgpLDxH=!EPyCh-b_ek+MY*ce$9t@p?K$uL9m;ipFBs_|DrR3PA#kzZ;ehS$%73egBO`;8LVDv0*sxX_Hn&o7xBkN^t;LZ~>VDn7!#4MoqOTxT_XGhhtV>S$(gD{`#Wn_Dp=8MVXN&(}#_d%Gv2qrJ4zMltvKA{VME)4ixpUIX*X5~wuVJRtF26Q>0D}b&HxS77fDY;_fF0y^+*tgolg0i{Jv6_qf5Lq|s`G=~$^)PS)nf(yZ)#4zYuB{<{E%-;kuOogV_)Xv+m5c|K<%G$MaM?&0=zF8l%vVGUkZ5m&%ZvXOj<U2Cj{3CC0eu}-D9n;Bw!l4G#bKK`Y)^bVIHn8vcz6P8c2F1Y1o|YQyMXRC=uM3?9!h$8bC>&`h8O-6h~~a$$V+>`?<I5}(ESGAowd!i@y6D*LlAhFWIqS=c|s2WJxJ&gpf3bU+=O4SSk#lU{tCsu2yzoM+RFhhrYwW}D131YLGn_dc#7O`8GTKxPeBE~(XVi<1+~8fB0EPmm&PsfUxB5sQY^d%^mTC%4QOu!JS2@0TL!xG(%bOIam2$r<gYiuza<$v#gba>lZ77aYPE=)=R{Ia%tGxwIN^Ob=>u}o-@(62=n0_zAoLTUpAz~Z(2vAH=+QnV{xk5OgFk8Lkoa#31{yEZ^6|_s0xDJH+1*n$2kuu;|26sP6wogXHpOoAlGH3&^jkFZUBJFT@}4^-%VLX$@1fy85>uUvG{c5G&A(<x|A=;eB1iuWG^`Xnv;-+g|Jjm~(Y%28pPg{mm%4k&YhH_#3PvqW4aV$04g1fCgJ@m*h5Qr1UBO_K57GTe;FH0p1lg0N<9Je^y9!ryj?+bC7ByVxetwGoOb-*8$EU>24d=nR<%7|DU4fim27K9Iv<N5{v>(XcS30U{FMyhgr13(am4a>tnD>b{dP}r6%TRfg>L|Jx=3FAqs)<8&GPg4LDuiAHv?`%BfYuDUsY!fFCq<Qc97l?1gmya3?rjK{G$KdU0$LkMrVjC!g0Bm{9`TofuMfU~t7x=!j*^M4FZGn{&111CEKVmsGzOXmKQxhqp5IGJm6%bvGww^p<}k7anVtdk3Reav+M7k(@ovVNx$tTUm$Z`183`AEmNy$_4Q-&|D#>_M(O_SJdnwPI)tf`DE!1B_q1Fy)rmM7GLYJCq`!f}dy{2`96FQ-E=}b<#4*d0mwg=jQ&>MkvB{U0Y7jdR9C2vp~+h=tF==fO6_~-^ByPta{f>I-v$Ql5b45Vo23G{cE+IkV+8~n}S`w-t3d_VC0iN6K>An=3zPn)t|mzm>Y2;|&m5TW=RJV_c6)vUQ{_Of+nk$XGjW}|8zrnFG0wR-8u9XI*=6S5IdGm?6E6wo^)E_Jblax)dFzCaiafn!MaSfCoAIY4s>y$k5L#7$IlzPkx^JOtiDvL^tYn7C}i22NxHzkrmy;6zTE5{wK^n@i({+a$=JOh)}4=)K}hG@wmYs)0(-2EJvW-v_IvW7?l_Hme||>czJz$h@4L19!}YJN`gHFbn+sggyXtHlg!?&iCTblC)$qzwuoJ(-xD#e+0UO(1k!B^lzt2AAXWl5O;hpgQDf6a|O_q7~iW5ieoS6el2TlyT`_Y-|Uyw@W8|5mo-4w{<<n!gon8%DS~aVt#HydakgC?9w#TR1HT^C=mz39g5L!GQQ{v1zZv`%r9#q=YSwP1mA@a_0j)cWHDKIt@)X*6`kT%R8Z~b1VSR)<Eg5n@obWVt<1V1P(Tz_LzX$wY@cX=EO=Djvmfhx#d<JTsO+0hkllC<<`SE#ZI6!_n2=ox4hk+iE)MbS=q<xLz#5t}N;@@chZ5pkSUxxHQlR+;6Jxb^?pf3^n3eZ;xeGTaAGMD&V)HxgO9DwGm`Zm-bC!5{?`d32V1o{@C?*RRqQmO7?tHj5jk(&qLyHI~ZmPwPvlkB_48>O%+mV88F_fX3(T0VhEpHery2lRbHKLGk6p&tSLn9!3z|4Ha)KtC_0@VDKPaq%2^iuek)e2p!cZ^+g!!2gTTQ$W8Y^jo0c5&CbS-=9l$Z`>D9KfvxE$s0cb{aI-f1N#(7xjEU9pGT(^E^V7R7c*x>$T;1Q*zZ_Fp{OBAp_qC9g?XpN*%`gwAoG6#9|%SHAl;vgr>2BF3@w#l@$JQ$wad#ueOa<86=>;@eZKWR0E#HaC3jkXnF7<wlfe~$o*!}(<1X@=yVv68GP*JZRw3CHfnG>xC7{3Y5|Q4Gah?|KADf?Ql%`dO`Wj?YRiGCWdI`{Kgw_IDo6wp-e_K>u@sQM2`@aFyHzb?t0<A~rWkBmoMz19Q%04+dtDh!0u4%<X@*)qh6wS@xhUVm)%Yil)XZj~dX~Z`H-xPd0@h!k-fWN}v=Ge~$i=|4aaD4jw>HF*Zy*p-ltm=Hy67Fe5PHPRcjlos10QY|ZT_<E5L03aVTT*rn&~}7o0=-t!wUVF~pKOIM5LE0B5TwPadK~YO#J#vDFHSo}^y<X9ZC{dI7Tn)OoC)FD4b(l?gKsa+^zY<45Z@7eC-9w>0?&KWk6B~>OHf^*<|fkE4QO{ldjRce&>NEIHE(FCzJ>3Fc6x_Y>K(^jH81ZP9UHM^l|GQ$mz>oPX#b+>T+4R|=54uKp<xIq8wm6kLI(jIESZ;`_h9V5<qwz3E%dnfs;iv1Mjw;t0m*$@b^&R3z5m-e=I$H{N8B#Xgb-~QIchlg5#UEAK5?kLGjk4UizRnJ>7ArM2WYN1)8C+t4%ru-@e3Pw*Lj%#rH#c+BV%ExCW&Z#W@takoY_R@G5eS0j%_ME$Wm%ffFCAe!pft77zh4tLdOHWhtNqtCx=|s9@ei>++KLDe2rqRCuYE<GtoV>$mREfpCZomuTiEFKMnkS;HOJE$7q@9jhc6|Shfw-1X+^c18~o5a@riAa}BQY<4*#3*fi5$Mf>mqJkEN^^5;<Cg+<~_e;>Y>yfhE|d_orhT_~G2qC4wu>MHleo0nEB@v#KfEF~M40bL&QQ0m%G?S&mcjju#AtElmZfUcG}Sdu$S_*Y5h@Y@JGH<9&gfUXs1`rGwKh+hYOJ@^f-2C@GOVHZ=BhiynVZ9C>ykol#Je$pO?Q=h;jw1b@f82HWNOkcEaA$}|PZQ!>PzYF|s@J|uH6a15e?g6@&(0xGnhwRI454%@RKhlo>6AUPNR-EZC{hpJAq;UbG^7|K`FI5@kE}C>q2+q&3`0)Vzc+geibH9P;I80(+yo#ZwWrtI<vuwh`cDwNeW%n0g&Wqygs5l&>Kt2rqh;Hux0of?)tp')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_expensive_items(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
