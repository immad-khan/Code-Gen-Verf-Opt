
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import round_and_sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}qJe^3-v9AEAP0pVm2O$8DG4HE*-5ExDNj$A!Jz(f*aB5ZP9hXL*kLZ*~VrAV-HCd0{o+4uv@7^i8N#&Dq-L5KPy&`4)0f{9uC14bMbL9X3*w{LgfWB2xK=jPq++xO%9>+|`3-`*-G2x5itmJk2;QUKr3JHfSvqzQ0^kaYW#hyLA?n#9tp!4=KAUo9tT`*VT6ovMsu-Lv9J`sZHZ3UiOCTSao?{68gb;mbE1XbeIFb_7$hQ%Nq8e_{%KWW$ZZd)IDhBz>ZpzY4S6n`9S|jE_M!SQy0-*lxm|1KbI#akGR+q2aO!WT!Hr+qwUU?O}3+>mk)N8r!vWk?X-8v4v;|Uf_Cou%FKEPaKjK5IX6RD|ZiW$UH{U<?KlPhRmNxI<)Il<52O3?wi0Ck_j0n^v+_%SuB&ZOE$|7%$jsADfz<CMIT$(ZEtKMtn}BF#wgIUbLWEkHzuYmbcfS9QoSjqi@wvA`b*NqyOy#?PN(zy?#QHQgThKKPqxL8v?<}@$<e36S-SCfdFVTA3`t+uI9MBYA%LZ~r+wE`-7%idS>%=r<eU6_ivLl3!>vQDDyfHS_1aCR6AqrEScu}R1ZpS^A)#!fj#(Yg+cJOOIDJ`~6@rG1WL~{ieQ}$uXv{~cI@}tUa|0%)_)05ydj3Rbt+x#h=TO?g6ORUuBS-{=BN#R&h>S8FHiXiOJ=~O2=1dhE9_^j2Wy4~n4Slt3NFVO2Xk8NaGzrIWV+0BlxU~j0Epr<ZvSANzXCTaNV?$+%wAyT8HMZn|_n?D=!Lskhw64!ED20SNzS(_ls5IEf&R}O8hCy;=gOupW=khUA;JaKl_6&ZNwMcW9P;4D<+zQ74-Tk-MRljdQ*iT$d3|DEc_zKKD7<HOXMySQZlvm@cl7p1ER*(Go>Ol`f2Ma;w>^xPv!vM*wt|Bz0Q6wM$MbKj=IxB{Qn+O$dfg6fFOs7e<j|mA3o}>3YR%pN*aj;{Vy2&&!`U%Fha8|_Wh1Um5#?m!t#u11m7<J-gy6a?v4KogA;y262h)IZYnai<QM^s=v%!B0wLL7r;b473tKlsMMTHih!FJt=a-ABiT8+E#uWNhl2rKX3tGSd=(h>FHK;P!X|6%B{89&+1}m?-h~vY4xR9R`*7G+B<kbtg+TKK(?|P;sSvRHK7}a0#bcGhCb?-T+Zs%$td115TUyZrXfBJ-na~p~)vBkV42iW9~T+realTjDkN~GIki+jh@`6!xT!Mv<DSD(~r`!YSkvy6+O+ejBlL5g=PXFB1*C~-#XTL<5*~$nQMnOrDK)3#Y5fEw%BUgh16~ks5sKr9#Ca4yv96v);xNqP)3Pdp1Rg~C+-#vWZvu4ol&Es!`4?JT0<E$Qc>Ke2n}dM(1pWqG3M5hyx}V#Z^w!cmS%V~9?Y{4A)@ih1m7Ggx*Z<tv0nEOFOe13{U(uGv;Tg0%@x7tdX8jK89peJinEfx@9nG-tPxZjJ3Q<!VrE7ZNef<DJ1xP<p8$t(ckIIj2QC$MS#v*UC8OzB85nKMvS)9aB=B4}8f9?g>eZ7S^avzDSOT4wmp}pXYJ*F_$P`D_(8HYMv|m3WnLpmfU?JL5Bg}4<+CQ5Ze26gG?wUud;vVBfCkg`=vF<x#3pA)C1H7)uQLn0W)HQGn=ZCEWUF;3bFa`g}*m<@>9vDSBPW$xB9n_am_K|ev<Eyd-fnac!*ATXDU9@(kM+f07_*d#03Bsky<Kirttu*u2z;T%(;`a**z`*eY#&J5nAHW_?QJwnZ6e&pNO=^QZuCwEuI`d6mB%_L@z3|8FknazQ8%io}97z}+abziQG<ScK{0!`_jwyF_%%z~lLUV^NOdv%BT6gL>^xoLpnEPyTAd813GvP#|5$ba7zVDp(nhCA=QL350DZT8F8q(n+ip2Yk^@qiNl13q-D<oe~Tpbomuo#5FfLH$toY=RT%`5Z=B>tU=!Z_X2cP8Q76!IfFD?4{|-nr4~PETj<x^3a<i3oo|y75~5dp<X|ty0Sh-eg&(`Wl*C|6jJ24twoOr_}<{>q;Csoq&@bo@o?iweq6_1PoNXbOik@ho_~HsL_@4YocdJOUykCW_q|D`+5Mp`S%M7(pR2iMK!qyR6AK!3cllm(&ax(e_5{')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_round_and_sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
