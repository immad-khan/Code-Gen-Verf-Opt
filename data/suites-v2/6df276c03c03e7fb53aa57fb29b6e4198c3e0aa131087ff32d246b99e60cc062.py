
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import max_product_tuple as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%02yOGp(_7@qOId|x3mA`w9;gxmzW>|R{-kXCJ@7ZiF)5-x3uK!a!zxM>l+Afq-BM2lLu2*pAa5~8h}!br|SXq8aWZT@r4%$%9?oX1t~V&><}e_sFj{_p?Kf7h;AmNk%Bvz^zOEXWP0!FizqmaACKlXlQSjYI}j)C7-y=W)y(Aw#}4!-q~H7o8U##*uR%x4_3`wilfje>hC$1-aTr<W`W|i4K-w4VCXUKku(vt%lW|UeFo+a~hoXKhTbcEDBaz9w}O=_gMkt>DxUPZgAv<r9lf_SnskXK+!s}di`97*SDF>0y{!AJPVeqy?%S$WGs0rY4G=sETY-xS`15J%_pFFiO~ehR5}iEn)oYLcQp^n#$0&+vqtSkdd=Rksogq82cBm_HYa=O!}5lOe_!Wap+s?4?Se;vKe3HR58*dg@&tdBk~f^Ew^H(iG4k<qDZKt$m9ZL{y8i%1pV@pjyS4P@DBjNmfYaV{ujkX125#3FIo9yykB$s4zlUYbocul1Ew&Rp9C`m=2bEw0k)3Sje7uL&>Q5zBXE4J02eELGA33fyTeboH(LJPb+h@!w@FA0xxS98H6Y{U}>2V%6KDL6mY278~qqUq6sgAtQqWtg5GFCT3ut<+bHT6XtpWqBC(+*L1Uz>K+UUtY{LR%>Ll4;{ToCq&DzQpqp{`T=G<S6DOi4vS-rQDVg$6=MXh&_Z_KpCxbhBJg@PhaVq><*RZAVsx=i|Nj`++OIdU`z<lI4-l%TprmqmZ%MxSfV`gDrkvpLZ35>E_P_g!JTCjVqMf%ihqw^<y_0M2GDoqF3TEpFB)v;)VL9{A=@sB?F49y@5(d92woV$!&n`Shw*;na|qiW<P#GlaLAhzpo2vMhsK<5LG;+qk-2=?ERW9f_JedZ0b3298ecxpZHH%wjU_Fvyf`3_2`oxTwynQ?aooOecB%VfzbUs$)|^Xd0d&Mt^1De?utR4q_5lGh*i*;0NfyU43UAkYem(M^K823x_A5R|G{~QLy758OR~9oABeGHNX6NhU-)_7pC5vm0-sa@!)a2r#VP41FHwAvHSc9pZ40ftGq1dwsxtyC><73*ah}98iNW{J-w~Z|42kHumyjsHELNyHQwTrT6TY_KSj)fHMsJE%+)Rb%pNn2v>HQA3Qb2ecm_xMe76*HXW4Q6&rVf9}PtqTfsQ+b{$z?(_d1UfXjN6Dc0yRR>6*A+Wvo5t^r^FP*CuMRJ!cgy!H9`fpki4T?%-7RT$BCK_??V`G8mOtZ|Sxz7VYGQc&Sg+1yQM<?UfjlzH_y|RH#HxS^7o_3$W;ZMPzt4_WChJqNl--|9Zng%MGV+gtqFxo*dt|fWcH3`P%uKx}HbaT}@~jo8cBYt-npZW<vWkrOym44y+bh!_R&4X#MP{440a{ge;6UZF(dOb`IwJ@CCNN9;F5!dNoS{X4AsX~dY#w`rl}&k-GuA({O7^F@Q!4qAKCUYwU#fS`D0h8n{KpvC8)`>i;5_~V`QTY(')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_max_product_tuple(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0.0001 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
