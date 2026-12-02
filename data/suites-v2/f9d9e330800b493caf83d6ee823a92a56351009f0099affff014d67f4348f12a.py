
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import pair_wise as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~#sdyG{_89!(D?h_VTs1$0ur4`#Qls9w%De}C~R<=Mcrm(iSu)Dk#x_msgfURJ~+Ne>ZMx#b+>gykkny9VSNZR^L)HK${ED4&ZS+8x>7@xOVyubOKnKNh3Id{*!%Y&x#`<=OS=JCxp-+c4U*>i_I&+Di^=a-?oxttWiqz+6a^?1yIA&~|!B;8GTu}+m#iRSg>=Djk{xx9hA!R3wRB(HnZplepyMYLCJLDGs}b5@g$<N#?V2S^J!Kw4u}H=6oe^owFwZGP9y*wxw1M5=BzwHgV8V=J027EK4)W=jSMx{}g;Y$I=T`!#`lLPb${Ix#s$0ixOC&A`IZg+mO-8OqjlP9@#rGAPVgl}C#tO+0O`7L*!#1_uZFR8I;cp8A(t*&Q9H)`-bY*9#qW1-XXL0Oz%+P9Q0wRIwe&ZAca%S&k%+WD}C@NO~=uP;XBm2gtSL0GUb-kZI%qxsDtluO|n{_2dA#fgB+1c7L19?5R#q)Ey{J)6Ey(fO58!TdmGcC!g+i{3i07+(FzNYrNiQ612B?6%tfeT#4kA)wn6C)xg&J8RP(YBRN2BAqU8<ZsWs#&#=F9*xxnm_YV7g!+!s;zgsugfmddd17sFCKyD`o$ZT?e%pnKJ+!PHgHSX*=SpKinxNA?J$njFHx93P-skLvQw@-E=M{D7HRI`8_APdO>vWOfYi(@*dR5NF0*Vv#U)@HFy&t36qB$GYIF4>DPi^=UI2gnlgC9ZlbB?ri|m>Qs2vnWdqd-?_j9xRO9c;@BJPqnv{Glm|Nf!@5H8`a6><N&#o9H5r!3O)nm&E$Z5box1`!~W`0-Lbu;+~BHvcB-6G>$;;``_~*D>f5+aH@V7Hfz{*ySwjwxwd8Bv^6T6=%IEWiu9KzQ!a4I7Y1OD-FlTY8b(`b|HXqqPv~g8w((F4H&RMi%QRmY6ot=w2?^wE^Q)%72f>O{zKA5-i$oM~o-_=pq^{T8#s~eEqh2(A|_h{vvSMJtZw6r=xjmL8+B{k7zA%v<QD!bBhRYbc97iHa)xv4lZXSNj&)gy<@bfX?j;k`OnYtSZgfNUn;tYxx=&ww;z-(n_F$y#^qE~P=?99lvTCat@<;+z%CoNbNG*;|w5EGi*oPAX5BmdJe<W3D3FlGu8wuCI^fJ4_D(ZP}i+2i@e|ZVxOuM0?X@y0BVxA$5hT3@wq^(!QS@AP<l~;P!I|`3{|L`jB%pw%}@J;05(Knu!@s(>h3b<j8l=uiy6Enw2BZKRNlOWeYZ)HM(yW#mH-4`P-ob`@7DDIi}3iEyr&8*K>uHdKPw}m0ogy^pOLkpBx~&$pNy593Xqi0kY3aa)?5QCUjx=XuOrsKN*ulWS6PhA*xflvT>-?IB@jHk#(z;k6bQ!03{FFB^%wjO*23Aumi_sFkz<U5T60(qVJY-MQ221nkvrrQDj<^9NWoF-BrmH8e5B<474-NOdj>LnLOsXW^%~0%w&SYseIgLE?l_4^Y1()GxeY&4yUbs$H|X7b0{as0dkW3q^>NoTV%D4G)aNC^{|)GL_R_esAwYf<~qymUhy0xqC7M>>dH;yX;z7<-e_CB)xA^5u${Y`$xRJqZYt7_<Z1HLmY$p1wJt`iUcHxONy|kabta<_UCP!gdMTgLZ$y@|uy~r|*<elgW8{x%9eXdI0rEKc<DTtoW;PY>W6<jR+%cln_wyMLHyR&^R~8keW#Wvf3tIRf-uMtXKtAlnJlC#TydKL_#WGG<(jW2klK!aYF6obXl{}x=P8*6i5Xr}rg!l<}2_)K8bGCL(YOn+@&skk5s5@tYPJareKkd2BvOOPJTp?}wKI3`mhn>%o1LO(vC*1O%bC;KU_Eq|qdj1Xc{z+8zd2)b!fgB)TBnQZs$N}<YyJ?(ut9L)tuibW><8t^QdVif38$jA&K0I)TM{L^KoHc;UcB0pYK4%XA$q7z=G|FfKl<8BGyxPV*A(@?)%17VG8Nxo(jQIroRdPW5OjC;^#Tid>qQ2&7i~DuYwYcB#lANe8;5*$+o{96RU0*L>Q>dfX2w`(L%2LxVp}BCwX8|fvC)ko;Qof1GzeNs^Z<7P$DRO{3P5!hyiQgdy$TOZ}my1yCh?ns_oe|x48!?#jXl%bE*p$AHH_noujlHe(F~N5Yy-vz+ilvA#2liR=XLapa99TUuQ(Q$1522p=SMAv|FhkFy@*j``<cH({`4KrleoPLKpO6FOr*_A}yNjyrrTQUqcX7FmrfzGAJtA{C7C5JI-_*V!`x!YveohXMUyuXx)tcbq>%2>8f?ptiK{parc@uXX&3B3TF~I_;7_|K*IY3?{f6*=fD{_Fm<i(sZF6PL(|Fxd3=oTIoaK5<9h&k1{Y#m*`Fz7PO=V4dgV{$e_D{t<398({$^0nLvjn&6l=3PM_Cvt<K0~}SKh!O%E!M=PRiQ1QcgCw#q|JJK?63P&9bG+S)8ga|w;YKvAnz#tEv<><lGP8JDzb6M|3XA-~bB?>ErmfpI?AvqrKDronTlxbNv?`o!=9C&AI=Zue=nxIhTuZJaZg2lc4v-=_K)tCg*PqA%@-jI<ULk+QEg$g}c{|ZngH~F%6ZSbh(9Ay@&HPJDGyhsqGfglw76z{(^zB?2^Oo0K^{P8w#UegX+O4sDQ(WoRxXew(5m%$8>!0#Vft!&Q+Wfnb@jqfR{%4YmacifmOS&%`)q75GoC6d3Z#4cNa)6Y`0rDz2K>kY(kpGbb<TZB+RiDb||1o;>Ub#Z?eZ>J%M-GsBa)9K>0g)xxz<hu-`i`e=D{6aXMKwPscrIZwTIj`gSyrWR+kI(a?*Y<E4v3h+alX^3N*71_&o7^}{*x1{x;Sb>ixb#7Kqis{<SKH2Tuly;N#p>TOb(E1e8(xMadibwLE7S);_JnAt?w?bseXmUHR={yTxcGRXG`r+r?P6d*y|`8KxXGzZ?TcnT8mLarFG3(>#B08n=L)Gb?kcf5)jeP8<-D}cJg*tKW}6{K&HF8N<n3a3pH7Cy(F=qMm^@lk00=;o#C23a+vM8wr7^5@pgznRX>A5o8f!TL1TQ1T4o4#s&e}5dqpCix}K@_h?Fa@jBU&k2T^@(i7Q#-S~u$a=o|HI#+G!%Y{|?7Tave`3hhao9%hX}3q~%+hZ4D>kqiB9B#M#bi*SF>?1;>Ugy&HC=eT?MT;>C09yvhflLKUd?>hF?T*vZGHW1n(xBaxk$6~g>*!QyE$?AF{_p@y^Dse$+@%V~b+-bCUNlc5ER@xDhT~10>4S%MtD&+&DH~EgdY?)U50g`n|TpHIi$SX3}hTe%LS8!TZ#B6AD#sR22z4NTR7^Bb{aC@vfHMq;VtnT4z^l%La4Uo0u09i*4kUV+b)$jGp2gnB3SB~AXM+APi7II*m!V;s$EEH3gOKl)(hp7E4Av@o;iuN95??n|Ig3Mp@1_iZ?uo2?uqBsF^FF8OqkppBiIY749B3H4;rk=rLdk4);f(}0xP<pHHdIhNt!L531iLQZ)^Nq_O*)&hUK0Md*4UsM%i5HF~#@}L%=!))?EncNX6b3--m9))WNzr0s-YfDM_KI$^SG+B@SKL3E#}nBr%*93_JaC798{))(3id4r+Blc+PWk5@e$wYKZ};suROQ%q>;|*i*mmRwQ_ZZs7nR1BACh;bT@Yw5SAB16XR>s}`F^NeykARxx4rbkKhQ}Uqy5KERgbHhvj#6Kov$k{^;u&d<p{|BrA6Wga8tAtlfHsedHNP&!1uC!3TF@4HaZ8`X+Xu#;&lE&cPCcY&PgXnbsas(>IW0O9yhRR{*=ZFtm21Efz_;kj-&U63CX=Nzd2#v;yX2q^v12Rqlz%^Vaf&&4fCom%SQi`onTsy;{9W+3m`+}0C~t=oEe-4m7~|{3Dk0uH3H-v<N$e?93YSQX=krq<xIximT_n^(x}~ybAgtgLglB~5J28V4v<I50rGBgfSe%*$a~PS{{yiCYNP')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_pair_wise(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
