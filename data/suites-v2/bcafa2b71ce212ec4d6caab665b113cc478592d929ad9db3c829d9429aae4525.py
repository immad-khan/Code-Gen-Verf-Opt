
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import neg_nos as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~eOXOtYp5rAhUxLb*nw7Qdo%*g`55e_&3CPx7Vk+X?MGzKF~u!kINg0V$Tj~qpOfXO*$!z0;#WRY#c!h=T=h+ts9>Nhnr-Mw=&yL;%zr=FXcs_N?M>gt}I83sYnJ9K8L_Fw-THB^7B{i{lAPVjB*vVTae6$<#<)a3K>=jso<G?Yt_c)s0!zWNQ1BDGrPa+p3p9L$w`K8T=y;dZqY39fRl`W>?5ayBi*R6BTNG_BA0Tc=vfb0L@E7%+EIxV-sQ?Rj~i`hQv?L(G%cJE9(h<7kaix$~&pZtzRnXk+j9+IKPat4KpQA#z={Em9MX<=r{e==s1TFh5uzsi8yt-5uFs{QNbTg_;UC%G!}GFoNf>uD{I{5H18328%eo5u+<=c{wuQ2=7r19g!N-o77kiPj%e9q#ZZ@9SKCucv@o|8I`nqMyoMpjR%jDO-mKZBPLKle|uW!l3*$DE3h<J#_33t&Ja5;z=Rbv>`+&|jlcbl)}FMU(7<l1T~1rP_HuPbZT6WFTpp|dRsySl)xeZo_Db9kp0T|WLB?KvBwPcm=>)})qOlkD22qIXyWv`3Z7?;dVe}x3w2102rzNio)&uK<4Zw!c-SmvBsK1IhQvPPL#>U#~O~9tkD5+U-*06h+o;QgsC%xGmY>|{ZqDjlmiXelwrJBDL*cxo(ghk<*;h7#?1CPE$+GM?(Hw4B<ckOA90pa#w2e2d9$=|tl)!M0EnypS7r+3FkEi;$mwP+V7w1%jR;u9)P=DVr}GDx@^*nNN?6QjM6RyWA@0Mn9kJN2cXW6J&k>;?7)`+$9;yY(_i)0T8cqWXuWCI1OfSB3k5{lNjC+iz1|KQ-f`gTTSy5O63s%rR%KNLr$liGAX!fWnE<rO60KXu!$4M}j}w8hlwT;r}>GSgFmbg^mJ8gJS|;X3je;6M3LLtwvt^D>yFtn`h**2d#K;$36Tzm=2ByCx8>3L9=q>&`cwGvn-MHnJ2<e2B&~i!D--h9rcuT)|-=c5bCaA)^s@2-`C!HUe|R%Dx|#rPpkuNs^cthHaG{I3(iZLGtv`lm7)PBH|(gp09@!q-I%m*24fxcE`}F_OTeXI2DmKn&bmS?eV2}U5cq182Bn!kq(n+;qf%~QwHB>cr3dJ0e^}-nmZnGK8gMPR4*UaL@7QD|sEWt1#<G+MNTjM8!A;<1a0|FKx;wZweO}L|+rb^+PH-2v+p%ec3eS$URkH%ljWsJR7%S7UCcC%9DMcJ>^4fjie(*qGr+~p7SKE;fgGa!l;4$#H<H)+je)gUsKAVwwB^%r)qsz?Qkgtc?yP>DR(~dXgfxfg$2YGk#EO-w53;Y}WXD|($mD8~2!3*F;@Dg}A@MU^4q~(D}Sa*$b!>n|#>VVG#uYuS7(UhI9)2Z6KyL!`>Yn8ZWZVp`M8q42Sxl-)B1O6N2UJSnW3|h|0#6ad|TUy7v;63m@_`o|}#iwQBq(Uw~1Rq70p4GasirbXkahK%XkHIIYN74#)hb*glp&hckW&&Tf$)AGHz~|r#@Fkd)%aPedNl(=BoPHMemwkvm8+;R3C8@ocDr~d}FsJh0f$zP;-CzPpWPu;FBR_(G^{`a(7TEC$9iKy%Gqv_==Om2d*M_2Ij*`8ZYspE4Ip>ehlC5oc8>-tuxfI<PMr(M|oQi7j*)$<-Q-cQr9cUc^MuJhGQVN<mpNP#aZcZnvyTBMQ7L0SuDRktvVru%>GiN-)f06WhdZ(H=aLrp?bR%+tH+)T$PE^k|IA11~BJ<}J-+)O;g`EQrRTGtrT`Mer{vNO(SO_d!s$VPQU4XixyQbH@+UrGWEf!tYb93xr`D9Ya&9Vyhslv&$mH<nFrIMW+m2+CeZZ7oMX=xNL1C|BLf#q%et;zHz-OIx(qGlzqvNMo{KKk{f)YM!1(lgEOP4@ZUYFIf1tX|3?JRS!Li+Ej@zuCgqMDDM_S|z)-YvJbW)65O*RP?U{)&=W<^}R{a`gAC{&wM(RzOEV>>-}oDAtE;d8-q>2reHJwQrr;~ozT9IM_cG5`wguv!B$Q#)3rx>)5--XPWRhHE)BP(wH@dO+k+h(hmVRp(R5Zf?vO#)N!_tCtzE!x!LCW4j7`O#5$*}X79H=DH4=BjlHI}Y!5&~5*wgWjwFEVB9G&MRdN1_v4fX;1f<FTHB)Y+mk-U*kU)K1S_05%ohSnUJ4*OyB{@?&`AUMcLJ$2*1HK)F9s^bv!9|{fwhl3*ut_X1s_xLsKQtMnhuI^fW3{&<f`U{;q3LFiN0mtU54D)^<Jr0q7bFyji;vq-fFdbdTgA>4s;G~khf3tq;GbD=A9J^;}d4Dk^m#3icR7YWB`7$v}#FEoBOP)dNOh-)|k$v^TvOu9?9TxTJqd5+XMB&+L?>XMOxPdd7iaJ9s&qKrcPDz~JxS7SX)f=}9(RvZM7+eA_1v8vQ!J6N`MWOiT$sUcq`Jy-M<>7KHxdL1Xt^!y4mj~-tQQetA6UR#_dbr5Xt2A49e_nMh240sjgNhd$as7O~M&u2&ZUi?ab)_?;y$#OZ0pEhOTa(f%X=hjmI2{@XIZtuqMk4xeN8ugd&Qkq(>pA2#v(-0mC9&PDUXnPths%4xeRk(sxC2YX!2{@e5Ip418^upr<Nb7e2=WLT9(9t3Rp9h#Z>*TpG0d~6eq3GpPi;Lx>q#eG^8Oa4!JYL}Xnh(y1D*xX<x0<W2U0%-dcHhof6T6XWE}5L-3rtyWpm~#GZ=2dD)ixwX_UxX@l<>sH@*N~tiNMPtk2mSgTkLH%@5DxL4FxaUIDKHj0s;GXk8kN5BKKlhE;dIfhBK(x4_%rol?;BuRRJ|CzXM1-T$!UUGN@wAAA6+PE}ka{$|FZ_Y=Qow}$')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_neg_nos(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
