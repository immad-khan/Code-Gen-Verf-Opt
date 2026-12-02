
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import new_tuple as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~%Bd3;Rg8o=?)l1ye2K@m%+Sc2F!)>2|ih)80MorqNI^3tHTqEr>VN^7lsSKQjQN~oo_T8i3gyKPgYRZF>oy5~1zPR5)`a%S<lfB4F0a^`v7^PYD<xs>eX<rS*Cq?P{b3>mukrj0VReTHP{dnOGT8mbd~Ds-Tih<NE@ZG2LOE<q$^n3^P|CiNdQI7tkVzT(5x2JlsUMIV<ShME(2$BRJ&drOy_xY7^&Z7-Mpd0q4h)rbJwPYIiTa%;P=fnh;u>F1M%eLrGZ^R)DGL$}rs-&Q&;J#u563*%#3rKRWTmiM&(J?WDLoo24CZE6^v-amJ(MTx5;!p#9geMKHp=7rZFALNGu5C|`&_HmqAbw-0IM9jia1cIO_6jLOlvSZ92W%#B>MJLCmB&Xb5`~3NHODu28??iD3R(#t7wUn7ws;ZJ?C<Ub<1j;~JC<md6s&Y52K~x}cMW_Uop$b%mYA)SzhkIQD-WXHHrVRG&B8=eGp$621T2LG6IIe7$ZdU#zLnqy}l)5g#>%m)49~wY7G=xSTzU!Bsa}zQ&g$Rg*X3!j>poMLIU-#RY{41M+7)47`#Xu~?K`UqtZJ;f*vn`D`rE#jU8O$lAj6Ncsa2=o{bOOd8(Z$ox+9x$iO3UN!M*Qy30}`MoBtkDpQe>9{y8pO)lYuEf^nt$65BkFZ7^ryMa@yD>qaP<;2oHCs$s5IBvZR23Autr)fm9d<!)*&<blmRFwJ%?4%<RJMH$ankmz*PE6pV&3Fc#i}aWEbxD8@dQ`h<0wm`Kb?@BvJQ4`GVKu}7LyWBat16PRa-n{=D>)syD-_<lujT119EDl#_FI>1dO%ruw|AH%<hDrP7W7#%-yYh-txy-Ca@-7NSNK7-jX2j;>&m=6n7v_!dBuC&C3WLX4@VF@gSWw0Dpz)BS(pql&@{@C*5M(vO^$0OisQmuitunxX}^{@dp!oNK<JUJ+Yuh>L}&9DWw!Zz3rJ7A}6e%6UG4i_x?81Xfi?{eJ2u3zkxP&Ftn&CSUybC@$yhSV3Gc{fS-KpO0Yeef;phXZgB4ykDVa#7r9a3*n>bVuMQ9E0QVJ)D4(a0*T<#u(SuS2}4Vkj9uZ#5@b<;72$Q7vQ3o{j{n~mQxNNahXs*!4<d)*WkLB{Yux|QnFg<{)g}U48JH^&&vaWo5PZIW;Tj+68#1@;di(Nx8V=?6YkhQ6}!RMJh(a@hYjK`5$?%D@O|?T{6KMwSyqrG7d7;dFFk_)!ed2SacP8->%$<P5cVlNgMZ*Tcxfaw8k>Bk9EN7)qcN_l(Q}x-icJaRi<Qqvn;I4BCv>FMgE#nq0ery-Ch!A)$fa>&R&%D+D7tlS(&d4?@EYWU{7?V_p&%5}xU!tiW(2feY@OALkR=F;LNRz9ibF7zfRY*~#uru7he4Dka0rxvvQQ2}p}Z!`LB_d6KB6M=DnVta0#%`!;;F9+={_o|ixkoG+ZK}uBWHD}0X3l()P_3nCe(#`wq^5srM*VJSZWng|M3^~DL?}VhlbDy8bcFk3K0+q&7ir)!+RmEc^}k**wN4uVjvdcpcS-MG*73VpY;dp(A$=n?VvrxLkH-nu^)c3=nHD^&LBDyvI}&DZqOZiK!S=JQ#Y@hlO+<f7bL;k&>NDWkBUw%f09iy%fw?4{RrA02EafV1cM>PHXGawuugWC;_Ac@jdk`Ls%Tnno@-c|Rw@aG!EhJ>@4`qJ1*27DR@106AB9vqQtGh;e-FmNc$fh1!$g>*NPToon5gl09Y@2HGc&fYm`wZ+VG4W%Q(+oRH`lv|nw~Mvl2y8EgP1|&Phcj@f=}TynEmR<V`Hk#fIOF^^I$$KfX`teEP}<b1eSVwbjuwbEpJ0u_(_jtIf+)lN>~M}VGXQ>bsGD{pQCeN^Fqja47{H2ZGer6XPV7<k*Z@NgZPrbn_x3+fvvC&wktBa_T1#NID^<p+^^tk*ahFfZrG!-UpKgLz?^JeH|!<eKKK^)!vQ#`$l=rmNFQn00ewfT!*B$S!ZA3WbyEunJbJgv2Ah?fx-F%p*PkHxNjL?k;RiSaXW^WE^U6%EYL(+H&J*SWT!c$-*}lTE-3VFsLDqfZ6#`t9XM$_|bRBLeMhj1G#V=}7rBUK%lKld|LOT2gH{o}<1-Ic3%`026GjABh9kTodci|q~hX?RCJcLIoCUZ3%LNQ7i#AD)Tz!P{1&)^?;?&+yIbJo&GF@+X%pa*a80R#AIbFTmOTlVzpTco5b?|+QKL>52rhg=W<xgihaHGgKiN;JPAHLqr5GW5~hl-}-Rkxy|0PR)Vpraq%6Kp6v}AQXbaPy~XYC=}CXIUeM+-1HX3i4Y7Wpd^&iy0x!Sb7Ct0%K9zKZr5LgP=GQ}7Ro^=l!ppX5h_7tr~*~Bo|*aWhs#(FQQsg#7*vNEP!noFZK$Kj?`DrOAAed;aqE(z9=rwhp#g+LLumB>cxHNYr}r04C_z(*fJkTt%^?a}Ks2<37>HH$BbSysnZL6B@X|SaD^j(FHqaK@L3@aY4$x8Sk<r*Zy|8H{W*6uR-Jm=4(Av*IInCkn-oJp|Krc_|J&BnJy&wtRR@{#q*@dN$K_nBj5A=n8&>sfCKxb+%n`KZw^DQdov%%y@0sfvv41uBW4y1az_gj{-DfGSJBp3nj!blheqhSn;btb)v4(7NLe8o7DjfV;FK1_s3@BvKLdSGd7d7nOocpt%3m<H3~V?_>UZa1UgiyM2<Lo;vCN6aAnComIc!Kd(<Vx;iY8@t>uHZ3*-#vC%vg?TU^7QpAQ5Ej8=74?waPM>~dUOq1++A>%UD_|w8Qgo_po@Vtqdq;2XADsPTHHb9?UJL8s3s?^uV58Q4!S3;w^nRAYL`PdT_+OHC6KsYpuobq!cGv+s;j64i8JFG@8N@EaegnH<52V3f*r%d8<izsHk6bTm8el$aPq%G^Cb6IN2jCzag74rk9D$>74366t)1>yPt$n9@VBbnHE}xeBi4!D038&yR`~YX*ES!TM;XGV$rX#moH>yI3M^V|9%X+bO?N4NJ8GeE*a22k>b+`e_caWai1p35Di+J-s@MjYJ0>45!{02AScen+&6|KzkZ?>4jP2x||-GRU0F5H9r@BsdXhw$i?6-%_5xFaZ}vHZgAG3hek2|R^o@DDr(FKK@!G@#XGxzY_i6u9d|u7Vz`HoN-s7kUcd4L)E1Uoe6R{J<Y_K>*~|<*?Dr9H14O&Ad7%o`P$qoSE58A|K_=4+S6)3PK?$3`HOaie_Cl*NP+`ohe3YlX#ts#UU6<KuIVCr6B~$Kv`YR>!55VO#O=mNhq<(Lj|Y^m7ubHe9Jkm!<YP=^ZL9v=dH?@tHB!(rpt2WsH`rzO0)gL6e*dns6p_WPz!299e5M!LOq@RoZ;!Cxy-{tb2s-B^~u`+!l5BFg2vDUnnDCbLNgVO-_1Ye(WhF*peXXSfM{q5F%S!J&<a{Z8(q%3od+YHK0MS!{k!&d1a1%U&;dF^C+Mum=+f&J%aPU^gXl`oZqOZiKmzoHM6&%4@=I2e')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_new_tuple(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
