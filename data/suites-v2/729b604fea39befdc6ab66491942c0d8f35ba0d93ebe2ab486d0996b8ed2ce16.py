
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sub_list as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?TKaW&55Z`0p{^2g#oECC$Ct%AYNLK`ki0YOGDNs;G3W-80xJ06OY3>ssg`OfQQz1S;6s3$JprS|x97I6(M1x2Qgc2@mzw`LnZ^oXP#}&S3&u={A8GAgoclWzqulI3(_rT)crT(I*mP}!)RUg_4Qw&Togtq_o_V&v0;>#B2Tpy+=ZPACSVJ`=+TD>)#%P~{+g(-HRddd{%p!$*NW71?Q0!a-a_RA<*jtr+Q#*R?^Yos4GR4AZJJ4B;dWtyuK2C(V`TWa0!nxVdLzK)o$^)|I!chqvDDZ!d<&l$j)&bCDZsoR#Fg4=Hv96=vfdiJlF?|;1KKBn^~{q<HG*rdPQYJUWB?8sxikhaS3mNQpCA0se`wZ&1e=rI`dM2wqd3y?p|_REIw1PYv!qhlY4b6|<lZ7f}{-aS9QU9FP3Ch19C51?aaG-I9F8DO2{eKzR@j+=;af*DnW9r<ODCS<$JN3wF-+Ycu-Aq-;MFX$L??egu*Ki(P4p+!PZdSi%KIWjO8!Z&|n{rC}RfV?qNv8uA#`lvz1v`qvjn1SPDzcbgbB`CmoO^^^9MxFW#I%h)!E0A0jBq1BMpI`Xw@x8Twwy5Qhqcf%s>5b448P}0umFto*k_~wWyJIUXCF$AS5lMmE7AB!{<t*6mUwrk=&Zo=dc#`z&4qBVNpsGafMY*o}&{Z=#<(UvCm|X|MF0uIMBf(k+4(7BcHxifvjj876f(FR*svquDY#<Sb%0SCWXZRSj3DnK5Y!W>s%38y~dTCgv3!7e9o8h+8=~Od4iJ|~)*Y@#XL>Qzzi$J6aaCjKZ5K>(Z{K%%r%JPBJeRSi{<a<~GYYFKS2Z@vJ(%y4e3dx1&6U;DO%Va5Ouxh!qT+C?3oat9Q7C{ez&B#C@XVV7?J5$!fX*CPw55zcu{3UO~#lf7cagS%sQ@#c$-Bp<zkd{N`()4-E-*&C)z^W6#CUiue%oq@9Qiv_2X*e!M&O>r^Od}#${iMJyZ2IWH$d+Mt)Kf&sq0-LI2_KWNaKwcORu&lqqkiRJ)j~gu7(C1dEI|QQZKB^kslNW|ua)?+m1yqm|KZ2c>a^3UK7W25R;8h)kU#{x*Q*<k{(kz$bdJ?p;~G$+xzwyq1MqB=txcFzo}(X5i|=ooUZlS;;8Zj1=<uGT%`TuP<rIN-t@#*b18g8IneaXJe#fC^Jwse>J^c07m&bqTlb2r@J#WlEul)4$&V#mTS~uTppv0J#;qfoOzdiZeWbXadKHSQH5*2LZjG`&_wkN`=5<N0)@tJ@etlExkzr%2>*h5VkA`m!moOMS96cY)ACvcSQt#SP3;sh4XU!zu^@Nng}M!wB8M=)PDl5M;kssJsq+)NJEPul3>>X@stAv}RAp<9@Vd@ZIkuO!Vzbhi-_-l!6fRWe|2|Brq2wgcZrjDh8{N)DBQhG2ax#VjNczDImOX+*U&A)7z?m()Xnf*dL@Yj%khR%>~E1)PS>{tXZl-UT)$eiz=3i)M`Y+W#JF2Aa%tV5vI&rn!-<mPL0CV%>r=-aXb_wG*4(N73yjvb&(SplO_HW2b&ZR7WNePAWe-5c>N_ER$v61oG_}aqDLP+NEbp@zIfJrf1$LG!6NaAQ4Ww!dhBG3y<C!9`6=9dKL+<pR^pRCDnKgL*KN41kWm+I5bDM<j;jlIZnFZY`pLfnLfqEP7(~9biuU^nr|kJ$#|L*;RJ(W>>1&sS$*-`g-yTJP*ST82y@gnA(g$JXVWVSJBmDa@^@GDnebhArOV2wfi}(|(|H_(h+p6&fxGOJ&Hq!{5&i')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sub_list(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
