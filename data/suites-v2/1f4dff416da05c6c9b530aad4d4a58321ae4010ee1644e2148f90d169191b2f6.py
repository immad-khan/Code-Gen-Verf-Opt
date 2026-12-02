
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import sort_numbers as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?S&2AGh5H7Tcw6vuqg(kEp8$c~6{3HlYToG@;BLv8$k(N@>UJwUf65b>ycJ1}deD>J8OE^^Z`fvWf8BhNF+Su55y7}i?`S15ee!cwnzW!X@xcr>Y=lPbHD{h;)?Bn8Uo?R?1=D`H*9GR(No-ebH%ddI%WqvikFk7<u;?w8LV#I4^tKDGM@TTm`;=A2qHd}(1-<H|(!V)Mfnd-Bet~uh17vJfweKT!|lzWT)>HyD?>{}HF`HmF*Zgqdf3LP;Dxa-JTDa&<WepoF@(X7-ZU&YW2%~4N&I=yZ5Wn|noyW#HJ_K1~tSsBCdVm{3h?Hn7ukZu$Wwb(+poskT7gHenS(TH4Lc?M>IyHsgs>>c%bqvdB!mXEvDNp*sh>S^PIZ3DN#4d)H~5|`)1WlP@nfVX0gxPe_e?6`95)=e}+NEd^c<?0oWMd?GU&64AM2od3226d-T)2TZl5A_^SXD{ddmQ{a(cJ{27lwsX-<T;?LuY4rgzv=wc4QS<nBychXGmMgkhy0Pe`Hd%H%XqQJl%OF!Cc|gUWMUM?czNo!K9gp+>?2Qj;+BA;;+6(O&x3$T2KV!HaL0n@Fm%aqibIXl(2_#Ud7>9Mno0*0n=wruvt97$v6leK^IjIJHsmjqq&x*jt}_!2I3kR~tEFCmUPpdrGD+zum5)}N<!b&$(teQ6D(PkB#fuOd=to+Gz?n60CUTr188MEq$mgEUSI=QCj}W6tJnxfpWjsfKub(wWrbk_XV8uUta{a*71`jz<_>gnS!@wnJ_f!S76rN2R@hlcH1H>Jn<^h%|3Ji^#fp*-!Cb7jq%5quCa##zhz92j{Y4OL-1C!i5M$ByBXjc}l_{E-PXc7SiNVus-xAcM=_R(|PcaZ6KC6wZq=Jy_4%bV^y+*34kU$+-XGa+5KsO~21%3P$-SHh>Bq%sKcE>r4N%w1V3-Y`Wv=0%DGO@hu(V_s*(KMk{(;%TotXp~j^8YSwe<5`=CLHwHq;X{HkJypWhW_c?AAamoBw&hOoq;rw8P1#!vIiG5pE{>AgI)=y+$BqNf@Tk26glJLdzWi5<_METrh}Q1WJs1`D^nl=3T+3p;-srtlywV)>au_^>lqrrfwP<lFI|V6X*=pBVf)Lbg#l}q1TII13SSRuRoj76C{)SfxP6#H@-pTBHC$wq(R@7~|OBfl?AlqC_@Q_wtwZjY$?Nyj_74agt7-p(yx$NU2f`)$pC}Zvs=s;I;?$P4T2^GGqi>Z5cw@#ST4kaP-akEx14Y-?=uvu}^raC*2{XJ9jAINZny$>6JuJVe9%}pQAB6W^%g;bw9iVC+q@;(|N5_*+F1PQUxsz`+>q!kzH)3vsTjxu$3EkqdL=2@4nUbo#$qf5u}A8E{jMDE;4Ae%!Mi%V;CHD}O<4xY!{lxGxNhZ;V-IqJmwjd)p~TIZu{QIoGBncTR^E-bq?HHiR5i>|9L)JRCXZtr_W78A!D(y4{#fAA9aJ%S#Dm;Vw0tF3BF{sWq3W?TMK7U$<$plIQ7j^7&UdFfTj%jzVZc-ta-Vt-UP-CKCAL^b8>3wdtYe(Kz&dMA2%9Wcqm!*{`Zp-tHn<0;XSqd2JG{;cEUgvte%)a;DB1%1T(Qzx;>Yf7JbAbx433Q86$3=|`!^p+Okf<E1>#B4ZG{H{?)gMfm&Za~FWv}NLfmT}0w2g&#YnfSSRN4asRrZ3}i!zk2yZ7q_1<$b^Z3zmtgWd')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_sort_numbers(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
