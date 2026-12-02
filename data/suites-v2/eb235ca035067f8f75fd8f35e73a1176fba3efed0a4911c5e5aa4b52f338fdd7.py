
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import freq_count as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~FbNsA;^5UyS`b8@O@gc_s-74hJLhd~5s)WXvs9z;YCQKYKzU=I!q<uJ&UAc`P}=s^%f5JUwLMNmY<gNpbkdVWD(`~mHut$fuPkrDB|CDZZ}mCJkaV&AfEULFhv_if$WSpK{)T!QM%63jORs7CeGmH^eg_0@KL^<aIqQ(xV&1dG*{ZCaht!p&ykJg>oS{j5It;-!XyvVLAPD=OY!(yok_@Z!v!TgZhu-If9kpLVuB!x8RC$(m(VLF~I{wOr<VH8@v;^Ubrx>P<<nb6Ufs=Cmaztc4(BP^0489byZBQ!a-B!LWIIv@vt19Bmw|){Ue{E=bvpnr93BP)YHE6lE?>KSxMM_Mqd<*({ZcHiKE5lv^blNfcRG^{9|v_4moi$zp}dJse9JyBD`v9c_p8k=erwd#+*dc6-n+Q8BjUVe0wTUEOJsl7X;_j<*h$npvlj+-3E#!X-7c8xoGT@%h~z2`P<vorGUAg1wNzCL8MriG)2q?l&1QKPU~g#<6uzNG?DmDRNP!2W{8uIF7;lEmDAwZ!xQUhNJWWi<BMAul;O*xjY-xzEZqj=Q*&IxX!`hog6XdgBN{_1YO8)Dtm);$BB!M*L6%dGHr7OAwy&=Iy&%>l?I589JtnC7G=~dIt$jN)fBnr5&*f*AGQ)fHW)X~qb5Ee3FeX{Mzo)#5bY)7C^az?dqkQ^+-ZhB{dCJ1;XJ{z0%k&PTMeXeVeFeoe3BWIeCiFc<fAY@ZZQYT!A`O=9Cc2yx2%PhToB}L15{;Es?N}JFD;6UeRpID_95S548XU%-Gycg7!AthAdO?oaWU>v$P&G!M?R3Xf#T9#Jz+7kLnS2JZo%V8xh0z9{rRMCD)GgLgu~aF$AZ59AEGzb0#~jMJVpBwL-?+>FlE3v;5}_o6#x~gYw6jd#dSf<JYzBQfFlR^bf}lb{QOyq4;9N3g{AboR?f64Jr3}2fywg+uIGFU<AE!aTO(p|(dK!N1t?*#o?0<bIsDjz%2$TETT_dc^2`@QW;KypBXKsDTi7&SvS&!ntCJ?gD%~3^n}!TYMW8M$C@r)dMRDZf%Yi-eJgw*%ci5Eu!G|Y&4!mrc3kRPq%Wvz9gb2>(tf@g&gaa!9u`;Pl97^TAV$la%9@pOV9T<9Bp37EGswfM_^TQfckBJv1s5>%VrNggS#(O5{{RH)*>cAIHyZ2a10Z{hJ)UH}ldfQ*6yEU~}s%9zV3rPm(TvA2CV{UpBlg(>B**I{`YD}#~arH`qabBleV4U7j2ncU$nnAc{uUk@3AK6P0CXXR)ARXMWM1^a!2@(O*_Xb@}EP?1#gNz7m$0rark6^|%LEB0EO-qo<u8DquG*N>a%jYrQc#F0ny}WIiAJW=>HOJv<bQmr?-m&L`qO_%92c`oV3ns+nG)dH*{7-q_XaM3+e1I~4*HXrXGpY%+i-B@E{F%_%)Bp3G@I5QPHFm5c0b)ht`#_2upFz>sIVUB!op-A7fsZ-|KD5$9!zA5W%88+hS1PJU2D)hOgGS0gj;iOOh;SHbAwTk%OwW1ZzNOogEIdF|tTJj)&!KjfS@kz{tm%)f3K{(-LLlWrh3(2fQDK`r_WA^H4#r+AMU_5fPLF-`ci>aYbhr~ku?BL4j6>C>!A?w8uD!n(GQFPxzJlK4{CsNd<J1_Y;$9`tE-jyzp}w*I^N?IS)itE@Ry83DPFVXY%D#{$$dY&9OM3g2M+aOy=#T}z_Ao8ot3(=U;j!h{mOeBuAS|u+q(DgB)i-ntI+J)JT;3kcdXJV>RrD?G`%ZFGc<?9mP!qc~(nF~Xhb(*oi2B|V1sWFw+Nm$MSXAmOtrEI*$jC)X(#8*xJ{2f`wB)54H?1>&IB|^s<iRYR5A}Tv7OmAv;_mim$(D3dbOr#YO$!tLOM@QiJu*c`6~V6_I~rT01|Rq*Pp27}8sYT)LI(aV+RvPicV;tsm1@v@u%qKQDJW&ozthzpmQ?WND(O@GpB9xwfC^w`V*j*E>@T*~e*u`3-Ng')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_freq_count(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
