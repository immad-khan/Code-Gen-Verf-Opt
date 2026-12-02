
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import nth_nums as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Q*32;<J8t%-Q8Iq8MkOL9|VIYJEi9nF3$xIR;i5!77(LiFt5g6X?gM{Hea=1t-xLXS=poCpu7vxw<7PbJPYSmebML<BSKtzKYKwU;f&}_gckbT`f-EVr{F>jDvYNt|v`uO_q<3IZE?$<I00Fb6{(Fy-5tOD_bKmxNKJtPK5jF6ZhF+&mxi3Jka!lfr|U9g!8f?bGJBqRxt*dTcr5(gv`A*m6_Xwo(0;pzg5V<71Tvj$SZT@@(jNEXOq&ZiL?Wf&w~A>KsFIB-f2xRMQBL@1yPfp52HVs|?`J3WBR#B*E7y3AxI2;zdBxDrXq1B6B5B8@(bAZsT;zgD|9@dHU19Nt8j122{j`h5b@5m16R(KNupjFY<w$N3W+T_Tw-S~3?4arL2tr4VMFoyjY|o_M&I#f?BD=MdN1xgj-j;p+BWFTk7g8_getuDCN~G@c=_t7y_QUNxNpVWpy%NCgf=WbLxCtPO#<qFMJL#U9wwQ%2Wh0M!JD<5s|KkkTBF709(J3&x?W+KhdM6&NDJ=sl(RX<IszOm|&mxS7<ru`E?J2#d)`nTJzIxcnsj7?}ezijXj}5?Oi1k?G?3nd#VImfK90fNO&(18M8&3CqfEnE>a0<3=Y}bTtHcF2IU<SOK%#;%(n~+y3fSXQw7Z(NjQE(OdONhx<A(faF+Bv;`J<5JEEej!V^&5t3N4CX-e&Iagpv@QyGjv_>5b)_&w>lf=$CFpjbe1qvpa$+X03oJm^np9onX^IMa?b$rJ!4-G6GmsT-yRAlbN(6+cYmfPmUWF1XyupOB{-G07tLRR&Hrm2nn%9njouLJxQhSlfRT|?iT{F=3F=*ifLQO{+>OuOALBY9QNQQ_YeC#MarzfjViTsr&dq$!K5E$4F=RihE}(aa!9mu{-a8T*&q9A`=8g2kI{DHV6q3mUsW69RZBfSi=Q({3#KHs{=;f6O?WcXH6qQIE#Gm^715>%TU8)%fa?XKN?aP0-zq{>9+2H7zqf9TQjOu84Q88aU{o_-85&Z*xY#Co%m6J7&JG+|u3K>fJv<C|HB_{Gm;&$6nSL7Ob3e*1Y4|IlD?&pa)X(k#N-mX|SOfW5{h_$asP<El8X*7alZMExT#=8w{!&)Ia)k$A(V3wlPFg62urne8+&h4)N`p0+E5DkRlUk-(oP%N*Hig#tN1Lxm>F_Z~7=>jg`NRl<D~RGn0+As0Iw#Idpd3BSLU`Y$M=ioK6BvF>Wv|cG$j=YbvoN-VsV(o0wW>0Sq_!EsEU=aOjEvGd~=#|2N~x9W){1uhsVxH+EJC*_!+Hmaci1-k}MMB)Q<WDHBEh(05MrSKa2hX#yj?Ij!zLjX?NotSOhi*APE=T;cZAsMOfeMU^3Sdu?~ht>JsZUXJ0v7ohEvk_+~5Yv-p;JCPq{c?4YSzB~D;KGVBji8kU+co>_gq4;iq`Kk0sClmHFR1a+_R>I|fs((yB3P#Ub9&7Xx6ErCa)lagf2P4`4hUnFg0f8axvS+x9T*tW(hq&x2b%EUU09u!IwBldq>X$p5M`MSTr`T@gu}vGc-ZCC&zAh{5rjDEgyM|wv5w@AmqmSwuBvP<yTr3mRiJFwjs*`wD4vb@+EL}u}IU~@jw^ly6vMt)7GWjq%jGt}s;AHb-57y$@V>Uilr_q%}StDKSxjHY7i)<DSUHhL))Z+=lY+z5&g{Fc%FKJ+@5yu#>t0zUFtE(hNir9Et>E%doBr#!0xhcH@2TE32w<Y1a>ElURC|DcuV@{icjc-Ui=@Z|OpiwSFR6d3U05Qg^Za26#7%<D6js3Vk!j#;#MzEeiB_8n!m=H=nV3I~n%C1|fmenA?dx3kp1=0h#U02RKNw#09cZ#6uevjTs^zBx{@4@*g#EoI3dUqzCbh=U*1mR{_K@h`H6$HWvhaagRknPjMB5UQSjvfsq=8mdy_ri(rv*QO1ySCi*ZHnuJgW$Rg?Hd=357!!7+X#dY1LW5`y`^La*gwBu=<k=LFWeU;oT1^3#-!N|J&Yq??b=*?Dr0}aZ$q)n<Z4uT1&B6~>~P)GuTCB*J9EeGT$prb^%HS3bCn#HTxf|>X$1WL9bX3I#W*l=LzQ!2a<v-c*8x;lLcL>lEU)ZQF}L@U&GW`g;o&+@tr-T^<$Ys2W_r<7<<$@~g1%5PW@vhZt#)3nB}}%xX6KhlLCatMChOT%WAdd5R#Tv7^OOrIPb?&bkR(zSLO#ww!SLdk12e6Fdqq$mE^eU_aPBf86%RLhc<HRo;a~?khv4{D*=wk#`G2i`JhE<Xzi4yK^0ZenHs$@PxU8sS*rfWnhhE~t3I=8*7j>i#cdajSFPjDUFMOF4-Cg>wUKdxD;&PmdTe;+5LVS-&#*HN#${O>sice?ma<zwSY^>>9WwAW|I}?^gPv5?SYp=UslTf%u_qmt$Q`^9}`*-#>6E56G0z)3ES$4|h@V9XiL_U$WO^=d}m{&(f0M2npfLe0AP+W+Uq1!>WHyA#$qgc`&b5#iZ5@``$;2ZWp2NzPJdT=2n^5GM{o7wB$Ii>F37Khra14bqce(dkIZg~#rtAoOBrBWBn>BB^D+`Db$k+1g$iFk$o8F3@h;C<?Yg=}ob`aaKeR?lQ0t|j+h#kx=x+x?}WH?Y^@{_7)(YxqGXoE5gs(FYelTJ@AS&>6WuwyN+$A@teatmis(>)B%5#PE9E^J7YDM|-y?xE3e+>4!8)II{iS`x(|nHw*C$fVl*Y-?cqjih+HP2GiQD{o3p@N+m}5s0oeozaRdz$1n?!)6PD-)0p0p(Q$sD%tfic`xc*xlxhRLi#5F2G@{{0i^g{`30h$pq~{y4$Ux!pZ-dMOp_}zP#EWpJVeEy93SP?Z|LGtf!=!JvL8(2K3~Cz%%huM!>o{<!-N;2&RpW0h&>ey|%QqTv+qJd+4{(St4;jrCh-W-Z!OhiG3#1!4YT>t$AI>qW@8+y$!U=;zF2=@*1oaqOd>N;r!JV$4>I6ToKp(+qKGyrc{HT6iqGOn`LPm8n;v-9@-;BzYN?Yv>LX5xUUkw7?9n0K<kc7qnUySmt6by#XILd7ra@nhV@VMzi;Bi%kInpQfJ4KCP)*;YI(<PKH!wQPN_<CW{-^!oNcW#@1DE&n2PlaL$NoaNmivCb~>meg7={=}{)@^M#*6ri7-`bs*_vE*(d)TD(IfQH+H=E#i3s%!vQQ+4#pN-gEJ1_RiqA0*yf%oUQ8Vd40uRUCPJ$u94TcL^-c$*878|(I1s}hS8o?>MUvL^*4zB5<&yJ&YVi`iRvY3WhBGuxQ4v-OJub{RJzDvy<>0z)((kycQUM3bZ{rQr9L_|>_yorAYL|L48=Nky!((;E#1wG`jL>HP-zqK5s@M&VX3Y19XkUx={!-|Drnw|eELzFhErN~Q0u-hTi?7G=i')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_nth_nums(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
