
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import move_zero as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~#t&2A$%40i1#bsT3LZ<3-wUtqV%o_yY0kSFM=J@vGw9%?N5vU!4egrY!GYX%lg`lCcjvbzWE*dvh?#edOx`(rYhe44#|xBKt6tKHCtr+yNK>2BE0!qYHZ?5Avp7vbafG7MMydBgC!hjz_pU9efSsK4Al!4<>2IbVB>E5g`L`O`GMo$}!r#$-RlZyr<o?7xp619`o8dmW#Kw+sGu8HU?1baD3x+cNGxOx_NYS7Epd!#WHf!f>xJNFCxHZ#jRb5zQ=8GK++*A|<m(-Hbya0GD9d(nQk-E+r&6f-nJ%@DquvV>Bapg4}U<0tx_N<ZOB+p+P(2>>bHoX*^CcHBaY5(Q;@6NK%)PcLSYw5s`aY#m?MXVcr>S>fXDeVn0Gx-D)azwM<PpO-UPhK;oR!B;Jxuqqo4iL2Mlde*zmx7%FV!@N@vmU?^?YGA&dtI}<JK2vjvT7fF;^ipkFUxp)Zxs0_T!Q9?Gg_GB|Q+I_ql$I^7F4tl8(=Jm~_MXGOJabZESn0C<j9DE0WHuKVHn>x=QzG_p^S{siay}LP(3WIB<jow9UXK>4Wj}HK$@C<ES210ZSmjNWI%({(^!s?}y5unFQH{tfk^8d$6lkH9OeZ@Hjm@jQPIst-`KL$?ckY#@f!{6`k@BPo=>7VfQYk2y7KV|zd44=Xfrfi?W@EnHEhtMdoM5ap!8XeJs?<+YO?4e7|l72><gfN|IMC49u+?iLNIw=V!$h^*>kOI-^brIy0{Z7Q+Gcd@ZyK>4+(b}?|8F(_)zVqjlCrd23w|W8srp7Sqh?)e9prqp;uolpC6PNn~U9{F1=q4*78{@en37jhuXpvrRZP{u60OSc-mulM+*Fuyo1C;bgWxGAaMu&53v|EF)9q*P>c9KSa1Uii$ryQsuq2+7y6r-%xsOO_>iB!;&&~i%JRCs2SR6J8&W4q__BqX&)go$i{!z!~ydP(;6BsB!OP<r4vtc3)vY-Bts)xNe#Xc3N6<+AY>OKO9fSX{@+$$0=*buDhqDRI@})+rJ>o#@8QW3`62^2Q9Au6$9e8Sna=3f{fg>8z<$gEI9<>`80Y2F`9GnkR7XoI5&a5tKZ8D|{)}%8W0~2Vv*0HFX*`SHP7nWjJg=2Sg)j4dAVLd1byj{u6@MO}z2ni;bUo-P#mU40Ve@xlPx(;+1$l=Z{wgZ~Y7;CGFp7Mc&CLZ;o0su<+){!$97pg6v$IFb{!m7v=%K;jXm|%gi^6*&Z%6u9_RkK{j=+kz?bIzc+>|b|1B~qq5y{|DEiO@vJS=`~dg$^_Shh;W0dbSt2hM0h%k|B~Z<xUPGjD!P%!Oq;LeT-V=eN<3KAjutj8+E3^>HycN(NHO{uFoOO{MynHs&j*weJIsw^JNaGx!z~?1-0>*4qR?`H~bY5z!rlDw36_*VcgQ%B!Cns7<>YVj1!lomdmi)w4lVk6K<aiUmOL6Ch6XCy8sO+1uX1>Nd$&s*h=IioX#}o?zeggB=gq;iqYA#zxc!GB7d9KXb*Ff%6?M0X0s6XJALq^&wKv92yBY#F6Ng}Bd#0q8ZI1~baR5+Qg$!Ot~qJ_NOOmm*f9frhCm2(88ye6gE*>qtF=;#P^%GWmQ8$eeKZc9HVOzLe#+T4SL2~Z~p^EW{WPz0sC6H2Yz7@fg*yaq4n%`#fw%Ep+ekG`?07w&6zKVWC%IqCM=$Y{9M8^<onP%rARQvar*(jg>J*c(I5;}IZIaWt!bP;}7FYL3jOkoWYFji~3%G&IHo86gwUbk(Vdc0+GW$LWmt_1+j-p_OVH-{A0H>1E<r@S{Bs$5ekrr?}$OsV$+%9|-{7ZqQ+BDEAEApa-p<pV`~(pJCu{^D$Rh9ewO%L1$tprYAG*NO1t!{}jIdw*NRh4MR~z+y5KbSD4ZM759+MXdBu+5mOlKUS-@k?Dg5k&jX$yem(;di}*=ZHOc^Ks;IAt0H~&hN7z&xwS~NP{e)L>AQG+pgvPaH66LRte~r|kyNz#=Y|#??P`<W8SJXTqZB9w2k?kq(1M8AB887;!CsUQ!c(;)MO@OFn5V2}U2lBIJWubOHa`<SdOQd}yfTB^X*03rl9wx&YmX++}2{gIcN5P2eX5SHqr2F;KnK!8#NV+LqhB!ph-7Mc0RX@b&bgVnmprn8KWYawIOjcPyB7AEED&P^QY^Oq-PHI}K+6q<QjM+}bEj}l<-S30dzuke%zPRJhC)jV|Z+D0!u{z8C58Q(xi2')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_move_zero(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
