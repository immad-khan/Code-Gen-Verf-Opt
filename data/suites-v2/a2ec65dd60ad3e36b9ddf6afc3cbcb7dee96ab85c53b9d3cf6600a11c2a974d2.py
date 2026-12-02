
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import max_difference as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~djO^6*u5T1SW=FRR~&8}knLDa>_ZWfjVytuG}i(o(v>cNBHQ6&s$40G`!xCcQa{(&G8Jme7X3CThH!5BQK2NB6ZiQvyg8xQWmM2(uUtEzim^>p`4_vGnirs!8)Q(g7-SJl0H?%5<sR?~Ac^7ZHt<bg=#OJpR&xX4K!%U3x-xdc@KatVt28W!-^5oy9?aTSfvfqW&&^B`XVj|JO831eaxY3>C1MjD67;yM~%1^HU=VW-1~&AS&8ahH5ZdF#!$67igTNICi8d?u>z&u1Wieq=*bpB>r2^)!8eS4nFx!SgaD8CEQ2Nrpw1JK*84ARY(Jx2vjxZ-M+NjejAB#O)-n$qD6cU}44K!?HH5B8iSj8ACrNIn`;v(WVa<;9Gx@5C6y)n$*^m1xQ1=s0Une5I?7A?Kk;@_+U_bE}qA6^j$1Tx%eryE$oF~FOd&_fIoktT<(GKipJ5;-@(B-$11kAFH-6tk}tfGimhi}9l`ibYeSLjSjl1h)F(r+b?l?O0Bu(sO2Q<j1Y@outXFsa-_i$IV)1QeuL34u>ZIm6SXh~4P@KJl<A>x+ybczY>^Kl6Pk*=#ngC7lG0Dj-<BNKAr%#=%#OD3`lOj3u%e)hl8_XYtE?5A%FXct)m)QQgs*0rt+=x=M$ih0apjLqvU@67X-JX5HF_|+=4%mLd$Fc)ah*-rB06TFF#pec)Z>I69LEf#mohuhQgDZOT=v=@<%8&+pxO^ZaKSD?bKqGpk41m^n*e`X(@uB)u(*j0}@Q;)Az5t_WUi(mQ@#ZR!J)R`_AjnUXjLdc?ePtiW59xq4eRu+XEhcdgU$HoBG9Ql3s82apA!rp}=7515<##1Pi!<{mAC+`0-dSk+khVwC6FoJH;lDf#o?G~TPm*+V7VhFb6IRh|=3%h3eb=<^6#H9;?eEsIxYvVHz1K2^QXmmbvY-Dm+rn~}1+MS37Qh~aL(=iZCz~J#W8RV%XO$_wNp0Vvc*)OEis2bQ$MH7TH#vM@ue23)hGuZJr8)@s4~pb{Qn6`)SC+_KrgG8bXU$PhfqXEj`C0Q-t?%M$gC9UHUrPL3Q2<dnaqH>C%3Bk&6YJ{A+VKFT*r?-cKiVt=po!p<tOuWPxjbQ`t9%)Lc!hc1&h{CLjHlw1FOm#ysT@soOy+0o)K!H8Dzby?I@z+5>!PyE$IXlfoCR<@8mP-X``W<<SYj26vVDDW-e#WgEF*H(X;!n}*4*wKH+yfpY9PY(8HDF6xN5|8Zk=5m?^w?E>0Z44c)qI`fS*T#&mdkDaqg<eP3~efSNELgq4J@#|11uDXY+j2>C%7FWc9AKa+%d?beVYI`c7;>%5{7q>mcimT^&w9S7Ud%;vVOB-{;?DG3mvGovb*=_$uxkXH<5+Iyx(bcNcMId9Lr=Qy~=%R|*wPJjhp(Up@l&y5@=l?K~4+6XQ;)T;Du%_3N=G`eu)v+6?CG#7qX8!hWykPNjdSbzD0ouCj0)v&yJ_#JlLab2j%B>k_;Af2VA+E3X%!r+a^`<Ta}gdo<))#}$FN`$j(Qx_b;ieLzE0JUp~nj&({QUDJrgr%%`9@1SP?qbzVcW=2N6_Gw7}refQ9BkI2e9k#D@g0W?LMbW&<by_(#?w*<Jn0L;cEf+21gmeNE9h2Y2{{xB|vZsqsvjS>I&(mu??z}q<>7_mWb4P#ZyqPrn!+eT3<oeFKA9Z^5pJZnlCa2ji8J+xVGj^2jn8t11s`q9uV@MviXEyjgGw!_4_06-tVv^oHv%i0is3swMpO1U0iR0|d*Wx)lXSQ#hoWJV*3sk?JKel`4yw`D8={fH!h6(wLA%NcT7sD*vLVaHISKd)LS|U*~n(R2;S@piZDt=9SbuY2`<=so${}`A#%~>4m&XD8*W4V4^Vgz#PaaWfm9!px7w*8(w{N^xZMRrVle>I!JiQb6>%KpD2<V*w')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_max_difference(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
