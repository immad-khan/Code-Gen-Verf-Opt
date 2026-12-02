
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import reverse_string_list as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}qK+iufL5N=~TNuv^YjsG!-Py<yWB8tQXS0=1lN}4F<P}Pr0Uxr=p+B-*k^K%nB_Rj3=9KJdD`QhyB?7!^!++IEx_NUH1n6GuQtc=;$`C|9W)WxT}Z$Is2u`9RV!=kU|LtX5Rsg`wae(e@@VSawQ`&1X-x8-he)pE?;;{5(_XL*$m<<8xkT|K@vhw9dZ*ZaG}eVy;@d;4qb{n*@A2XotT$vhXkd&}#gte(PSyWxGy<EbhiI;ykwhe&hnrCFCN%k8~c)#D|R=DN;T_PzZz?^|h>L>kBC&sj&Cb+pyQ-BP0Sjwsx^rRZ%#7w@`vqmI(A7~!3S!vzVvWWwo?giKPPq(F-JK`jMR`NSi}2Z%1NZurDQ#=nGTV>-;UF&E`o^lQZLRP?I_?>|;JPVCjREIr?`!gpe?re&PQU6fnn-z$IAh!g<9KchyZFd&`_EaItwJ@87+8aM_ubI75XliejxjiShYnh_o(q$4?_)a>O?gnU9Zmp>PBilK=143%(}?5*ernOo5kv0;WK@{$nf6C!r%D7@E2ADKD|?`3F@ag^DqFiI*3KaRpX9UeN7PdG*WqG1`##i9I#3Dyz(=9T4wsM%TlGQ`52Sv!3Pd_Yy<KU&v3nz<!VAH#m=>AYIv_US&EVSBdB;bG&^S{4#!Tv`HWWY4GL7+y9koLP~suwNI46lgCT;UNLrqgN2W0}er)OhAHqeBGR?N2~}1^|(1>O6H-FjI*E;$~Z6TGQ(UjD%aS7pu8|2j38(C1p6lB9QDc5jbHM4LN|$;=Gn(D(f3nM63)Z6QqDt8#qxv*8$kIAZctQ*L9EqkFkq$p6@fQGGI>U{m4>gKK$8=2b~wYru!7!-{Ik&k#up*IV~CM6JgpK))X*|Pi5FfM>+M5-)k1P&Kn$7{12%M2)1+!ca;M<;)1(qa@--3(OrNm+W7?Ez!Lf$lS|Kf=cuytW`3_eDcb@|+n`MhhHA!ZrCn#L()uJThaNL|}FCsk0c2Xb*++yf1_CSLw28)Jud*RkOY&{V}98DnZWKYHtN0U_hU{F4}1j3lzTL}RiojU$hlES^B85-c|w2^=uzF75S?1%ti-}&_+Y5~<PYMzZC5X6}8@1iPDg)^9USxrKe?;}L6Oo*a0j{k*V&c1X|2=+_K4t@Km{gSdzU)RyNKCXHvS08teKW^UC`Qv7LtVh4!kp=n9akFoN&8Ca(Q?+@$sEgzJ?Uz+xhw9|Xo0}hxyN_3Oe%x*z>(RU4WI?{)9B-QNn=W2&s;8}eR;<3fT_5|hoYHpo*Q*z4*^1~LVid?+7ipP`7zJWk^yr?dqzMpSl^~zbxD{h2N6*7jxs$=q2Xj33M*+dL+>RZy2h|JJ?%KHQl!=ovfq*QP0R-p9In=rL6&EZ#mxU$nj}HK>Z5MQDy>p0vPi12(t#g(tpI5EN;8_9ir1{c>t$mzy0mDcG$JVj%SOGZP+zaI;gV4xGb$llYMMid#F?a_1cMJ@C{u%rPzXD|iZK}Ycm@&03i%dHuUUX)rP0ygV!316CPG;>i%Ip&+Q=VjRx|vk^l&blJF)RIE4mJG)t7^}U)(HG-0<F{N<QWAot;(2B$!O_uA*vNh+?5T0+|Z)IJ%Hr#e9E^55G(U?9j#HWgjxj#&3sixL##`=Qkf~)!NtaCc|s>RQ?i8%j?w?=2!WM(a$<>try*$)=X)UE8+Sc2$j+fZW_|LQ`2#e&(qLjeKtm_xOrDd(Fh^d^JJt%c6ueihK<^-TslJ04>Z*OWQW?|^4ffZrT`@uz1Uh5bnGgsE^8wHt!#0FqwJ<a2bU-~zd!ftt^7??`M{iu1xGxbFrFSxZHZYW5!cZVJ!>E4V+uQ^97Wke+pgNau=)BWsxK+DCQupzCk5qk<-KYnNlW#tw9-M#o&4}8^y+fk*F_~(~cINq59C2~W^Q<grO5Pz+ck(VLYI7Q`9$VG)xyUs7L~Kn@pO6%-O`8Phw(lPobSZAy+zd<#*!<<v{<dH`^woh4UM^QHqNaa?NSry%n*H7ViF2o!aTiImVCUh9ABNLsu=()7k9;-x3n=v4D*')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_reverse_string_list(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
