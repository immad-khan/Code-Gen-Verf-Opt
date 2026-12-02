
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import odd_Equivalent as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~dhOKuZE5H*f%EP_Lj5E}v{{0xFf-8(+Y4zWVOhGitgjun#GaSBer#d3nVMP@p&r@G&(>Yni=k?bhb^?miKx+Z78Mx)WIowITM>+j5Y@0_n@^&izv{q<>mGOZ81ucpnxL>^4)=WZ1g#`5{CU@3f7jn*nMH*xh(cvOw#^F7}j#G2I&OQNx{T1bg|t!FcaJ-0p#pO8arY2R-|R2l9qL^YRkw}m%m=NYq;xMx|!cBkMMb3nu%G2bS3Z>3y8;9cqv;@g!HcQ5SOg*dq&hL1gOqAEf*GI*E>r8*4Bybe|<hyDyS`lFAwa^4%Epq61g$~~r*ofXV+J~2C+gCL^dKuGhh97&&rk^)oR1YpWqeF=ImxgHje=suS%MC;P_-l7~)l-~kTjC#wSUc#(-XtJHuG#yUZzFWpP27?P}j(PmfD@Z6&z_S*9oXnp~30LBWl=r?uUo68@#j_Ls2pJP7mtglNlxx6@)ocoz5yw^e1VE>62s52iED$mjl>o__zY*t<=GQKv7KasOgKH6no*5R%=ihcLgK|rO`=jg2RB=d{r?o0x`!7s#TkP(?*5JBrUt37I^3Iy$9TC%$jG6Z`{Y+~4Td{0^z{=c7^vIC7qN^q3FqMuz*obt6q}y=Aybo#G!GO~!h9hJQW99);FodOaz=_WcOT9An7uk36c_E#Tl&&?E%tV9uZnwA=0M2o$!)n|X8E5_v;?(&#@UC2pdk%g6VZDP<D8URC#*yCFI$mFxPKOetB}ETg?#?~`i&D*Dehi%|vKOZXc5BDiUmSzqD2xn)Okx`!c#Axt9dgNHwbEp$q)Iqc4kYW__%5f)Dagb73auFp1Sv?8u$PJ@)co4_LA=;9JM1Zx*Bs=yZ~jx*pe1uvsarI<j+Z>_#r?I2(Mttm8CR!*Rzgo19w68M>!GC$l|yMLJ5rk9(*N}V;d;FuYHGWSu4u2JbIv4n6a')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_odd_Equivalent(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
