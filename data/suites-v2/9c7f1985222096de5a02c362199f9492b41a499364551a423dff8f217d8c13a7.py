
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import Find_Min as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1E9&2QX96u0*)n=K!ue6>J7K+rZt;#=jbh$?N}w1g~4Q`EEwy4h@;O*Xs9bVHgE7Z3+7KyPpW36&3(TZ=$Kf<q((68r_=sy8mafH-i8kiyP5e&excy!P7829;KN@r=iB-n@D5&2Qe!UVTGRl)m&;we{yrnh^42(qgJb5FuvDeoKppJekm#)@d9M_!7CkWOW&yTMr?5@3)#qHbXscwdtjWC5t;LpaQMImQ=l-uN5zW20-X{0uCv@L5k~C&_3hao|hSI0*&x>hFTJ^&c?wSZMIp7UKr}QY)p!vPes--r(>8xW;SPdLqn_yZ*3^!{nnRnO29W|Gcp;sthXC<2WgV^=};hye}|N%e~0K!XhKC)f{$MyYTV+WZ31x=&kW~zV<47<wor2_(;7paFw}~nPCDGs@@bvfm7z`<YL#c4g)xcjBF#x{<~S)V`AHq3L55hUS+Mz;#7xZ_Y(dN$Vc7KTO@!Pm9xTX&v!%JYS_S9EOZC=&t1eeAA=GH%++3qsYBnfOoNJ&`U9YgQ;)0G!bCpT7P;KJEVyRg{vz1z-&i4d^v?h2nJZ*uedw3hz4*H^_-$BSuLUs{yFU<UXRNvEvI%B9cL!D*5XQ*{UZ5ZmDiz_b_n-Z7f^YiZzFKshoLOG0;iI=g(Lk|)1Fd>g{lY<^5<S{?ae24(zZ$IdMr~|7(4}hFh6T3l(J%sE9_Ef8VgzO{aL1I5d4dyLiQ$!)=t@an@ZG_xT$Q^C_@Y<du2&XueTSZXd+MF&J>g$HOXlWPphaM;72`|r%{Lj)Kn-Z52+5GLc$L5%sy`286I-*4MBq2{h-P43TL&&q7F`@&6JO|3A0bwf?Nf<Nlg5uqTxNMUb7c|ggH*k4-%h9JQ2rW?#EBT4Wf<9GWXj<N#uhc4YQ>A(nrzacd*MbH0c$}ST)GO9kxVKua>?)&5$?`v(onC0wSiNOts*6>etyN|lb)21Tg%2y1pyQtTalsd66l}du+vY(%(h3vO2q8fpq0B%KfvH}F9;Din-+`&6Y@4Cx5}5%%<iujHE4WdYbl9T6IU_OkM)6#ihL`aUFZvi0&<_BoZme>CD_RcZr5>*Uad~`(lg?=8^NQl$^C%pN>KAF>-u<V@H&DqfD!DGb=92ZkyMBDdweeuwq*k6-<EZh?-)3@t+M&f{Y&A;136Ds!KTv=aY?ipEsf~~H7iVy`JXw6nf<}OfD8Ruz<0nTNuP^r7xTkP>WM&R&=Z0!!T<D*eZXO;$jj<zfgr$|##6&WyHFSYV7fefI9xcTKtP=y#=nx@?p?HK44T?tz8SoP=jy)rpC&yw6^;l3Z-5tKdO|i^WiSYWFuisuh|I~}i`bR&%dvWQtlgoNd8QJ~GvEhUI*`IQka`gkt`rvnePJE^BZ`JI)ecNB}6%PswvRm8a1kgqRw^E?p|G_g5XU<kw;!3fLQSES}S!5dY@|gW3tZQqLE}x}@i~{#m=4VeMw1^8sCuhzL9M|+y{f63)p0`DEt{^x+SR5+$7pF8dOkU;YkDYEVpta>lpf`bH1q)DUTuytppa;h-Z>vF;bpY1xTmyR%L&CvprJ}qiQ9m<Nu+Gchd@=vdm3_<1l$SsI;J&``p@aJ9{cm2r?bo9R^$TxJ{x&<dV_E<HhhMI3z1FJn@QFXI8e>wc`)hA3<KUq@`FynXkG9lCHT!Q2)){9e%=r;FzsvzeK}{6Tn72|7-UUUfQxe{2WRnF|P?+~Yrot>Y`8ZXcWFgnR%<?VP6SK0C;3L5?#rh}N9qvWH0Qa)`AU@{sta!KtOVy`2o5I=3eDj49;Z{!0(z2WZCcLj|zXEPjBx^1z6UpeRdyhS)PM6+1-)DTlC|0P?4q1C`A}<!aZ-J5POg)LfC6JsL)@Um<X|h%~#wS*L*#!OjraW;9<2J}D7zl@8tZzQ>VgA&|!^`@m#o8-p|2VPS*|mqPP4rJ+YxXrJUUt~mZ(knWzckb`J?P61!u!IPjfvx9k&j=|oq(ffywoi`EWjFmP>6J`jdlaCcgs$ssTgT`#&6b{6GV;KG|p+QNSD+)kmE-sRc`maGqjLi+^X3ySMneOzAOttBl<S}$^Qk_1;9(I82(<9Zxinxr%mR|AC3n|5wQeufK#IY{8BJRL9UDz+q{iOg03>)b(+MXF3U)ElvfSxM%IJIY9by4`@<rfnx2v*eIlSDQ9ExZ@gXJ22wK_{{;?w!SGyq(YS`_s2+5)_=Qb?;pYYB;0}APIQ~%#)5G<o0I*hTlK;uh6&b8Zr6(zUCe8iPo64gacVtIo*%M~OJvwgFVIbKEpE-|4OS|`1g9e|5h*ig}pG%?Q-;xheE_x#v?fL+~FBJkq|1y?rzk6Ig>L9nprN_@ta1mx{Sgruk=2?7+`o&~{K{#-aoz%3Fv?w6f6C!9)7jJ;qy$qmKI9%yzdC;36Kpzgxdy|NeH6l90D;MhVF{xU|;Z$sQDWAXeyI11mrD07lvQyC`l;;s+?r464^TmLI7I902KYTI_J?}AtxGYuOyHQUp%HA>A=bb~YC?k37^0*=6NZjMH0VLXW5Ab}lE_yj*QAl|3~B(_$-*nK@A>`QdfIigLVN_znnANSaY#UYw1U{8r35czHoU1*jBV}dHk0W3Z6F#lOyU9Dbe5eraLJWOFU*(sT;<n52-?H-O1AKgRm=+OIwT;Oel|5cTv*x@EE0B0ov`#83auz7dhBwMqNj(+Ux;l*{wZqE248@5r}&Ob$tDx&0!?1k(;2r*lnIaZ!ovXaR8b0hdjRU5!KH8YBPOO3&DQ5$TP0V?N4N=x<WF`Rqx(8=Ly5%(1JSv;gK$!~HxZk0s7%jrtaM9#bf&F(;#5z;SgZUX$g7A~i`63&+4OJ4*{N3RF_DA{hAuDmG513AiN$923d;`%t<P`VN6NV>>r+yrn+@_Fkn=AI#g6z=3dJf4?wN$lib`ho{-itKaIK1Kne+Jl$h3?sf<{k?^F%vY7Qm{I+k03f=yf6noftx!QzbsP^cTQ{;+?K=0#rWA(D7<B#T*m3(u=pp#tF>RX^VF&t2<V)8f6AJ)jrBI<;i}06(sVcv9GVQhJNuyWLgFe|?^+2uG3&KP`GmnfSl7}JdamvoHT7<(Mcir{P^s2AMwSNH`l?|=')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_Find_Min(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
