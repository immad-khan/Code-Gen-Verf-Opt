
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import rectangle_area as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${@tdpML?7#{|caW~izB`I<VxlT3uzN}g-wJuLC$tCj1Wyhve+l3;kb!}Csmd!R+<&sNj*Jh`vgk`BmH7Z39qT5C!)qadU=QQ)}{PB68_xzssocH&>@9!MKNE(f1OczR%e+HRTAC0NcP4csP#=T{FO?K*Ig}4W0rasfwEW{m6CqFb*SK}f&YRb{3e~uTe;{)}%vjLnC`Fk*Nqa722$l!$a^pAzlcoyN35V0sD;!(&I5JhCrVHB|y(qMKK#X2zU#Ww=+!H&pAxYxjga-lpD#qE|>R{_HUMmezT%hBAq(m0G_D4%16@wFgC+E1$EWET_3NaUG-8_6zRQ1Wwu91eG6^MiF6&hv3e2#6x`yoFJE4jI(ig(x8qk>>+N0mKY#ggV|56?0j%03y!_#YVsw^}N5&|D6epGBUnNkjGU+qKG_FxFoy4FzPS+VEA+a#aV#y&3Tv35k+l^jet>kd0^%FY%2)KFmMa@u%jbMZ!rt1eM)CTNVq}xfeS6NIFatsbhRnI8zXWyUp>kQdjpe(D}8!9C$$xDA}iADl#k9hMZbWvm?a)JTQ4+)8+HEKTgM9Rz+grbi;iWrNcF=g_b){z6(3PY*i9^2I>%dS3I5q+eo_IGIb%*urc`hgk7p(}nYpEw3sXDaA+4Sey<)q~0#%A)Fu0sFXXYo27%Dq>Mqd+Q8sz=Q=w|h94g)6~Xa-()&Kls7905KhXdGLnSCX`r%nleag8s0$5gQ5#0FWAa;>WOFLyE>=_i)c!^u5Li3v&)37b-_lQedpuR9u}_HHYH3ph-oZ7I@q%b>-2e1UYufX*!X9p(H`PJgvJK*Y$Bpc0tvLOYEhxJ9Ho<zL;&}xrJN-wWaTN@JPXtq>C#<GVZ=t!J$D!wev5GAzD-9wJ#v{Q5y!&t*C#^rqizu9(M=bwOh0P1}QN&-1qO=Ox7q!am9w8f*w;yfG@9fxwgM1PMA069xkXbp=i>v%d1kn9qwR+@A1OM<cL~Ka;AVZKG?7xf3IXj!7k{nmvxhLd)gQ#StB5$t>2Xnj+L`1)Du)9w|UIPx_Lf@2HRiUt=#DG5hHRFN@FHX)Nsj}I_b!5^cW@$>3Pa2YsPFTCIA#5B{T4#_g!NONX_gGto5;EJ+C#L5PmW@gOHN=hVnoGNykuhfpON_SvYZ4qxY7pj5&k=-obp2fBXHO<a}!iQ3C`$5Adv3+KsRaDh<YRc%V=-Nw<$erk`Z|rMz5$OxoU`6ZJ965=P;sx#gKI)<P6Z!!xL3ve%v>BVepu_vTSZ7>8m4oJNlv=Dr}iqPn)!=b<K|FV+ekbltdd43@Dzzh#yGT%<-oR(^X}y3^^tDo!ZvH#FsMLmmepK2U}edle&8+Yn^{`UUztd0~-HOgIZdPV3Ao<W|#gc&L%gw$rI8@(|K-a44B4&_LRIW0!lh-T;#HR{1hVSKA>(JVYKLEC5g`qe8E_YhI8Bqs%ktSIgNjN*T}Vg-aX@$>`q6bMXO=b`YX{A}A)bYZ4;_U9BpUU1XF*&GvZbCiVZl573udYz>=bDRv*krW$$eIEHe>uO7EnxPov5dIw0COI6i_d>KoMX^1#&;l}VFkFIQI*QTAnm;w^w8+xWyl`QGu{MP=ix5!L^VgnjQ9vT8+*3^{*$RhW5g!>cI+f@jSok|>~?aAm&^{unzL<*3Z3a%P{J(y0esNQ@YrJq77%AN+UokhYTiarKok&u*=`S>X!_TZGDq#{G&c}lLBye+IBlG7%q!TL}+-`RqK7gwi^aet?f8^t83Yfo4skCxou<=xwVAseIKP3Y)gsf!b<D_LK3y04_*Me!s1HcL2$5tsS|&6W35Af$!2mBns<g*2(i(*uv|6uopmE%gop5qTORgc;bg(QH21170DX(rQXml@4b=<9Q?Og8LvkkDaKum6W41OB!~j?V1N6>x`J2+OpY**6i{O#@}yW1|hcs>>mcDk7CfUUBm61WFRkCFtb4Qw{_=etgKL=m`pHJH|R&xO$-oT%D&#qnPlBYk`{RyD0l%%UZKY0U-y4SQR$bDLilew$R-~0naHeQEQA|@BY@lRre$dN4=zZ1gJuK9Kc~Kmx>UCUxdi{a%>i|~&sR0pbC5X#bbu>E;wr6vcFLD!B#*p8oCeOF-DiaiEO=sc;HmNEMUOF}Qmsyxn=QaT(;DQzLaAwUSWe`P^0S}OntuTuF0)q')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_rectangle_area(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
