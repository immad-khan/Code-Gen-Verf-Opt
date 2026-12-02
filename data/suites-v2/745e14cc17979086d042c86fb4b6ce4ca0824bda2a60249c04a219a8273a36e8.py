
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sum_list as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~c(ORN+{aChE5-f#DPjJmk~Kr~?&G$e9TlU+EV3C4Kw#OeLRK||)aM-QAhdJwNBo=k{GPGI6?qeKbuz;Xa%Fd2gQ_&wzDbE|v1da9?or)OrLn^3Q(tE;A`yQ;cA&6N|SQmHw1B^dlUHZ}m!G=S#;yoP;q0A2#HNA-m};PGt$hX&vX;ZX(vkI@+RjRO!w6UamGorG3k@(5vkC|VWT2jioo*az5f3i^)6d6WpCtY-jJ0n~7Mg3YX&lpH4>=K(tv=TT7;*3*mjB4SqYm2a3qgjj$&fL#EZ=CsyJ;&-jR{>^FlMeX%>#qVxg;?>izajCt2;TQNlCiq8+{&suFak4|+(=RXf%S-+8^6+V;UtaB(*ThpdSX}7_ORL>rd5wJUkmp&&yce5=?77^QpGg-ttQ#C|tMTQ|`kMGncZNL+9rDWP+29vF1@HvG;{kBLB7(0C_Y;6DL9RpCrVv&>YysE@M2`l1k8c5Z2;g4;4*+b!3#TnF)UqNZBwPTnQ%Qy-+n*KSWXD}^m00Vm#}NU25paoWN&pLQYSnL317=h8M^y+X(elAUEBXKt3#!Fvw-yX*UlmtzA+hv~oQRfvV`_-?+FYNd*LzTiq8GzUia%o}Mm6Xf)|mC;`sVCw$jmn}O&n8<A~`ThG<t29{SF(5n8VMc_B#?P^)i500K95ylil)L5dppsCEatDV>Xr*$1Ep&7rAu)`=6eEHGR$;JXrP-^KfsS<k2{14vuZ6&8&y-41hN4qVNAR>vdl9ou`)_p>1JO)!bs@mLGTw4}xre8fQ64w%FLmtb4s(%z6pw$SXk=iv*=0n(9#s8MqBpDCwEw7A(<Mh>V_Q0vn0*QZRTQTF>Fef5;1E16%cUgm~d$Y$b*AfKB#ni0DNkl!Ez4^gJgSv%>;={2qWi*mn!S&BXq5Z>{B<tOpr0Ss@PTlTEYe&n{ly`muG<rJ<wd!JZ0|#~&``#&4>6u4D~Y4VP1@_-GiUZ;E`RJ40;=b<|JJ|NQmS_s$n^)F*#96`dJ#I_fj{@hzn)-rrrAwuyr`^DNg?>c*Mslas=|w-#NS#5K`IkXphJO=R}La>b4!mYP!80xXSnb|Kge;0@LCz;=VhMfq=OsT(XW!(S@6CGq2O8rYL-;D+jcs0NO8uqT5ZHsx?{QL-#z5t1B`?XB{K2N<PsPS%HvJK^pr8FEgRi)*Us2qWMj!TS!eyXsg-%0uJ3gZ+ya9xy#4B5j;wgi8*b=p=iR=29+s`q?e8Vnd44HkEAo9R6EsN12?A@#>~0w#vx+zKmks$S2lTGN)JzTWAw&>sdhEMePep3VrH&#E^nQhl(>!K*GmbeqoW?*cvgHe8MNOTdWwyUZWitnjDfkdd=wz#V9ZhzWe;p_nC6}KH7`YG1yEx!U(@eCMPX>_t&NALw7#g;HRIRg3b3yic$wHpiSi6!O?xjVe+NWTIr6YZaiZnDXTlld6GrQoDQhd_Z&y%r)OU*YwyM~$0MzbSu+Il2r?xWJjj^Dg2*380Evb0BLK<7g0A4vL}e_a@5VOha-cz=E`v|lnT$3^L+TDx?eVF$8Aev!jnFy3WFk<fCWXXm>&+cqM)IHt*%270Rl`v04L%OCn5$3r96t5;=U3b2#@G#<A4Pn3B*j08J&%~|LF|OgbU2QNfpNO#I#??<d*ep9Y!Lbng2;3tuzX_uOwl(=E=@I0!xa&t>0U9>N2~BCNJ+0E1HQ-9+L-)GmZW4XN0O;<aX>vDLyywCdVx7#raY(%Pu4z5X)DdWInny|<1f$tu2ID(ScgbbT-PXasK^hWWtO>?Wk^*ik5Ro5Et(WUZgT5|Qf#78(0sEG#!1KwnoyLR%33hf(axH0;v*+Tt}KZz-E-x9qt8+^(^mq-fQGXVs~fZ)VbkGkIntc8wgA^NM=E4f=M;r^tc%BuEJHBaD5oe=jLG7S_0~k)6U$UUnTnJ4aE-K+6``HmWIjr#5<I0^APSLX(FlRCWm)hv5oX*xQtspVS%i#<=OmeN*xq2z+1QrWoqhVM57}@beY+4qN*XfJGE2SNe*{TkR~8plGCP*Y4#?El$9iIZ6R8R$?=@x`=hQaQN{01X?tH`gY!oPqS;Bg40X?cjTD<m+gx0shv|+cN>#zTI=I$4hzj{R?M&wwS^r}}hlMFg-cVDFwW88h!p5#tbtou@rsA|P3Lqb$fDs}T1HdH%DEomP2JYTdR1^J=!{pAU;eN2l)B%6r1r`$DKs?Q}qIA+v5G72M(ahB?L;)2oom0WQ=Ii)W-8V1y*5-BaV6t+nY;bc+F6{Rqxdc)b_?$l0oh8z}{boE?88J2x$7Pp6A(Ewc+nJi0<^*v*$d+l5Ud$F>g5yi*iL~$7{SJ5%q*fwSvYnsUhld{D4lD(qHr7SVXq&`wW$8(QKBCYQ3<G+P^i^sotwWkOJ4<}+P=|oUZqO4wRwn#j#YhznDHzs(pW2>lnj^HUhw|d#s5x;?s+-oc)R`e`3?2gQ$ZXeUpSu~oi)ltwa?xD30Q?pDVpo*fMes@S-ASyy8R>Jf05px3x{!>}_CV;o_agQIi8?3B!gVoh;u(l@KD=RbxO8=VZ1^gOMitsd{@c8tomH2e-dKb6Mm0W|(IdMBd0!CeZ&z`&}OnZxHQReK2Q8lCflpWzpC<$E?vqbgHdsSl8ti<<kV1!^@Hopo{=F4vK@=-prE1B=e$?Ho00eD;9iU')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sum_list(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
