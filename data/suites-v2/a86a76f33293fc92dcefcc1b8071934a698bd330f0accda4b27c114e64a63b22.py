
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import digits as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?SX-rgC6n?Wg!@#f%`yxA(LAGI-0UUP`L3U9T7Z8h<3j^pN`v~chv}$T>qgG>$#;s{xDz2?swKm3RYZKe1!Ky*4R-V?>wOWm~b6(P!`|fS(JZAnp!r|WUp6{IRoV#%8F2gVy$t98X2P?CF%wp>&_g{;FvUI>lgjvv9Ut$b8|E7pRMiFMI4xG-Q@k-3H&CQC#;Ij@(td?Yatv_LP4}45$XpjP}e_Ld?bV$fC?PtUc>xElRSiNKYamy|1EOb$ft<?-`$?-9)gs^~tF^Az}zJM{FxTO<VxZ#%Hz*2_eh$&tjR-bvuY%m#l^cAq+`6DH9*dPk|CNRy!nLdFr3D_8J8Ge?BQ8-@$i+6EL7?}$Wl!wedr92FzVt4~$7=>Gg1M;`arFP48V6g^Q)UVX6Zm>k)YlTp&D=5n%GVg2v#r+VK<>O+4DH<fzf=*InIw8vexMe9sH59j81It6)5>9D80xT~+klTHJOl9ydhKL6D3qL-OD5hOh3{%ORqN`Nok5NoRD4)Lu^~T`-l#)s?7gKAsk#&LEC8WkuC>A{=3v^UW_{^n~UtiyVhg#fXp>Vn=f4ad^j9YF~ePc1jR8FaGCdJ|u8CCWfmE|T92OXrcb3{z$^Z```?i5ZiRfBgV1Piv2R1}J&^4<#Z;jKP`j0TD(XR-IG_)I3X!J4TtVN?ub0J&zf%05O(&8nnW93ktSy+=hXiCU|T+=<v0Dqp#j!UxEFnPB0x*wgY!g?j`28#GfYqL0-+sAEb8#~@E*h$h$sZNEC|Wm;T{*gnhK`YGs&EbExBvZ%8v>XEN%={@O((f!Ia{cDBI%G`7bV}cES>7)%EzN1cLyDMySts6L#k!zXymcO>AyDdH+)y0%&=c!wsR8{)is$UnSHUAX%QN;dfQpN<48(nUhw<<O?_S2w&QHtR<6liSBRK0O|daS0Yy0cPlnc#Ua)!pq;@Mp2#hxRuWm4{9Hy=%?53*pz=?*tXgP0)-V*CuNWHS-dZqIc9(^sbcJ&|tfk_uN{P5fGCSo%%BQY{T95t!01A-cfQH-IPhXzY~k(S86YKnipiYiWn25_5F}FS>>h%(cN%kOW&-kv(#A<dz{_%)=!@Vi@g8&*>b+6kIXyAN$+`b_!Ps=)~c$tMN=D|=dA1PnzeQ8IZ;drV<=D$7AQR$)1zC;TTNrtj0rZ*4NFq<g2z`F4ulZ-nc_%(dQG~7zA?8)?-BFn77lGL^0TsJ5w192;5~qy2+&@#&vCp(LUVbx<3^F!!t420635o{S<VIU(EctHh&GV2tb0pLbmuz@AH+&~cBy!11|d0t$Sf;6GC|Q0rXE$rQ<y@S!cwcWb)m7HOo<Z38^brZ>{W~Sb({LCy1f+tWXX|*?)*q+xQNX#7qS7(<vXF*B1h(ShfDI?vRCWtY}rMhOBnus%0)=$f(SvE(>d1VKz}=P>tY`F9=B{x3Q05;5P8<VD$ncD!wT6%Z~m+l!Cf7=ON7?p{t4qEEeYF049zP>RCf<X@O(%gk`H2+^>xrj@eq629;#0PTImo~3cOwl?Mna4tHcpcI@{}mFB*{cwA#jN_kZ@^7cTP+l%MYO{tg{R=DH4p)Yg5-ya#6ue(D{s(748$+JOAWIS=Rd#}vx!ibYE6Ue8B{cxDRS$9D&AFG>ttH7jX`gpZWvd^a+4cXu(#Uh6n}ZDjNO9}Vwi6nD=~OZ36|6XZ$h!kqy8N^@F0fMRf-9jk}9`Qhi8UDTa5gNiLwXPy&%B3r0-PK*pGH#VN_+2$+bYbV`#?Vx=W<9uMuds)~I?+9bb7?e2@gZ9!NkTGLSa&(XlKNIldaWqhw)WxSK-K+Md8A<oDN+bO3ynz${HaCeO-#z?DH6S;*3*aYUj*XizHg_tXDpq7viC5@U;}Qa+CM=mN<Kwvt!^`)bQ+di#D$(Q(cx)=K(flk{*ja@$#GRSblGIhZGCPGKZ`b1(;x@~zs1;fVbCVAFTyD{g+@ullkw!XS2W%eYwGV0G`c9?``i>{1G##lcwwfW|4XQ{rA|JSYsqpvMY#38R`kd-`$35KH8nv&n%=A2eqak>P4L6e13_G6kcnq0kHiybP)YxQ4`o@CA?W6aH9hJY4XJhM4?(wXeienTRBd!-Dzp57uuYIOoq{QAp=aD#UA*BXTo=j-fZ1nipJXpW5VWqCW$)jtS#>Vad)rSknTp|xWv0t$&s+J+bQ-^q8@&Y{>MFht*q1AP;?RZPZd|7?J?NrLvl9}QLo>@Gz;rRU3Wp2dZ;C~}4bwQPWgnGa}UDlLk5TW~__Kt>BWL!`H`5wb{Q4bgHF@UEMhWAOy3C**diPAH3`YQdsw|HkIDD56AsB<P%Zi-9JO3BWmAWt&F9Bz`+xPerj0C$ArJ+^srTyoCrtHr+rFK@WvHH=^PNkZ?Z$V*SY+JQfb&h}64IK|Vr*+g|1KeAgQAMhput49<>#S5GrA(SWkIzzk^vuU=~{{d4BDg^')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_digits(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
