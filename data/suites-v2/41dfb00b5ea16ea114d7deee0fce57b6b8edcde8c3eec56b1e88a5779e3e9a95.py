
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import Split as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}qKeUMgD7{9mudUxMVc8j#{BqG$*R8oT?iA_`!ZIfCm5fv3TlBA|6DpDARVSEgOVHjV-V8+K_7z~DCScAdf#V`!|)Y{)UbDwjcbDneGd-KQs_P+O=^E}UazR$TGi-I5+Sk)1B{cEr3f-;`U-2hd9Y5)e>@h-x<2tQlnMRoC;s1{Qd;9a=@2rz(^?bS3715pE@m?Tskzb-cddH{M7V>Q3K&A9w;XJ==*>#tMMGUAnYVPHoWs9jm35$Hy}lGK72TA4QfiOFb!djNZhYHz?nfIfg0Kq*P19&efe&8`$iM#V-AXmwiB_5~aa=ob$VhXQf%5!VAnAMry0{b`_>B7Q3Ig!qQ|;eY{*I2S*R9l|`(SS>SvQmkTZ^sJ^tM*#-L@1jAnDH`}*s`qU}g8@TQHdNdvHri7QoYzpmFqc;}+^;1|L25v2X$0UHz(}T`Xq0U6%I>5Fw9uAM9Sb;)OI{-iy>O>bXhmo=U<{Y{guol5B8{<tlQ@lWG7T=r!tJ1;EI1x;itJc|#WkU<7H=iJO#qxGSbSoVVPjr~O360YGl=UXz+{2zlt4^0%`V+6Id>}HOj&bgY6}tC?a`c?q8*jLi>3jl3ma((tU99;u4QR8b%t!@x{3~~#ZsX*6EKT=T)QJjAsb0GpwrN~fZ3ex9Qrvou;aMonoRvn_=9D#64%>2!1<M8rHN~BKHx%UyMotdO^j-pogEhd77E5*l;qkyZ>%J^n!2fK$0fviF<^<ndMSHXF~KB~)MbE(n|4`Bte9qud?adfCD%@ArD(<B3czx{hZdP(v%uBYzo^M#pRodP6<}pNAovD3Wj+HLUaN@VHGtKEmDb2svJzZ+n^wy=w-&GtaILdBtB>S$N?U(DU<2TK<^pNC!k>eb_BR4H0XB25y0Ma_Q)9#~C5qP;(!<Swtz6yP0<jA-6EZXz^_~^ct$^FOk!w;Irbmk@F9o(Dx*c$b;7d%AP=-o`6^ewC{7!C`yHd=OM^%Z0CF$#Kz&)<McqmvsrPW&Ppq}zxz<q%G`EDKv>{^uJ0MQ(S9bFFs9%4cZ3BD9NZ?3YU{i}fp7_JWk9uaK*sO)5Us;#zCEiE&|9|Jt@Y*XsX1(J!BSa2stPXM0eTViae&9P4u#)C`oyyz*w(|~6H&(dz5i=QfrFIq`DRv5E94|st&ukXZYg55eXz6f}UT=r$=yhP0uOVi<m@w@-qjaLUOg}y@jdlm2+x6$iC=C0Z2@jCM~xbLDj0B-``5}e&>S+knaZUT%2-v+$n_@1u`P<qYWr71S=60i4!Exj-MzM4-}!T62t(o|yk0PrDc?xUbWWlPW0rmMADrH=uhaLJjUHwwJcD_aIX_!RINU*YkCJRO6{h6#87oc8(!po25~G9ND$nPPXMg8eJv^)=tpH?m4CHr$YYUTR<8azlQ{8Gc`ZVPd5TXz$%Yy}Kg%0q~<>zMlebn$%m84kbSWej(y2xBnW5<-)WGbPBMO?r(tKX`qTt$=3BGx?ic}dAr0v0Dro!Ed+1I20{m~bvgJK;BQy^X{S-!f~7RB+VBmYWzlxP4#E06Wyj0dN?6p|i|*QJH(-x%nX3tYDAF!yyiX}+FQAh)7lgK#n1-uFD$US!)zJ#8_39SlDYSi~5I9b5op%$SuD^zWMr{}m)P;U`uaBu^xCGL=Q3azOBpbpc$*4#_8}ZaV%vvzgdj{?4Qo-l}Hv0pbVx{>ChVMX;xPMYPq9+LT0vtfQIS^019qUWi1-Y7pJ|RVrAbyFxtC%RX`Min3I?(iW8M@b#cIT=X_QT3UnBn=CxXK-f7RG8h`h(<Qe&4s<(|hkQ05pyu0gZbe8NW;YB14r`rvwP7o)V5y&BY%Gx`RToOO<Y_sj`dI27}s=&|Bk7Ale6Fwfmu1J`6A%a5Rt55t&2MdzV+ChZ_loqqukRWrDW|pC*kv+X~X(cS0+LWw|$_fVHFHc*r{%Fec8F6^m7db|4Y&QcrLqc#RF66+8e;;@U-fkXog2AapV}_xPli_7j{vcj-^mU#b3|3jVD^GMnJ&wTDly-CXn8=N9uspgS8$%@e`;bS{&R3h$HX>?iePI#kj>7&H(SBhDl;(PTkSQ&Rle%xZR{L|<D;p)xfkmk9T2iA;JH1e^wF<9;>W$)wV?jZ|Y5-5FSZHee=T77@qgMs$vyNxdH~#KvScXw2dA&ZVE{;b~szuK`7JL1S*|1A|n;E&%cQat86;&E@MCEpNF9ycT5X7o}D)v5`ffaWQGh(<<ivlx1BssVBXg#nk#N!P8P63YYo~l<(vn5u0Tp)7<4bGh-XEZb}P#@kqQJtgjS;eTCdoW@wPD-dOq+y%G$s2CNF5(bQ|vT8}k#p0zI3R)hE&H@gZ>!&6t*OEvAKmR{Ei+FU31%O*2f^|LMZ??e&34m8&D<guYbFP4}}fv2@}0|;#dY~mzUqS`EXjH#WoXaXhqP2jMFR8S+Uz!JKOB*IgNqPrC|wgGP8`GDrN{s-V*@O}')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_Split(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
