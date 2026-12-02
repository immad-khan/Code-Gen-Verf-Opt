
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import re_arrange_array as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?TYp88g6kg}<*E#DPkCxZn?e^W#+C?6bB=JMiNhHZD-5(N(M7NnJQIaB}lst-DArX;B6!}5QBTDk>M98B}evs}xT=#OuT+K1pm~)J|=3M*SALFjG*LckFjWNd@Ypk`lBg?X*I%``t{@cE^L1zDL{F}j_v%PTDg{vNrK9IlRw?()DW|bQ;1riFF72H)FARwkdObvjb#Hul<^{xQ<6ZHNJWIy=x03)ec6#S<42LjAW-#xId2=vcD^=vDU637>z?Q0+}1Gxx(8yIGF2#`a890sHSauAS%fo!cS&p<LWS7h<p<Jlh2zi)$R6lVXzRiCh^F_3Kt)TFLR>(~WC$fa@C`02aqaH`{oy10(of&qQTAwMMW*P>Qptfq}(#Go3bki3-`HCRvxhCY7{Lu=4V9EpDxf&ywV1)D0|b3(cWm)bQsqSrh72l7krymcVE!Ogr;OdSp67$C<2IWFK~7neFVORZ8+CzoT;CiL+@PN1rK=<8D5V9vyF)Evku%384^B&$v|%xJoA7OjEgwxX7_eCi}>(BHBMUxiXcf>`)YM!ZrJq#3>%a-EE9fg*_dDIREfa)R{G&75Y*sX$H(Wr_aNk5|oLI9?K8a6^xS@v<9w%*ZyzOH6mB_P9Z_>0UI-s?+(%rJF8OWz`v;>E*aAt(o42%u`elyVK7^KHvW&*9+=@gzKv$M8UGq52o3OX6IQn!y40!0le}nHrFiRHrLJ$x_(Z4)Wh~|)}<&==OQ0jM0!Q;q1btde?moWxy^=5niU~gb-w3o%i3(u(k@j%Wz_}f@P+2C?{#G%y{=tMb4~R663^>JCc@$1YKco}aO2_{+r&-K;Gn%M-AGn^5)?0~{XQy~Fu`qBFt7jpP4J%+x2N<-inTQ@9@UcUrqnR8kc!ED88VX$UzuYOBjb9K7IisU34IEh=Wr2E^DBbOxzfWVqIsVZK6Mqf>NkVVHgn2nVNyk|q01=7)lgKRuEt!u#;`E4o-pf;?bq6AQP+AfJ6mr+U5aS;HQ#kWu9s8^?S6XGWS^yWpsj?aDg9ZhOb}D53EYy&I*PD+UN_6C8+dTTxh}@l4pD5b>)&n!auZd`1ef|B9D`NmGj3AGrTYL`=h-yPTGY*aT+^E&=Sk}pnoXSPTRqbQCYlbeJtH2=%uF_SqhFM@7O&d^@rvw`YuKRA(f#%9$TIRwk22wTz}9H4wCJll&_bka%KV~7`7BG12NEMFo`ThlDGm3XlKs0psM2eHk&)VeH;{WIRYL8LoC?|msjk9f5@++=i+uO7kT&d~GJ$!HGi?dQ?new$&$Oh8^`Mp5=JhWf)G}d`AY6(cFwAod(3cv;)Pq1C0`f4BNBHy^2h(Dd!0hkHi1ewvnW8Pbn;&h?p~nmhjVsq>aDDNz(dKr@E2y9pw5Z2%5j$~BPZ(xqIpNwgqHy%^Mvhvv#FLV~0VbDT(^GikX)n!^_O%_uKZB-I2YeCXKnxq6Rk%nzOM~#77X+vCjV;j5%LlGDKaVUgWb%m=?v-t$!o7TWk^0XytS@D0hj$srC*^P<c_Zd<k&zsJ1<0$CQYVr1Z?AbNmEN@ujjc+->nIU!UEjcE54}Ysjk<E=YdPvd1=1o0NMgGmJK%T|$Xh{uLJQP#@`MvD`JD+Dj<=DSbj!{G)j@4G>v0h0GF!e5VQwDll~TMS#(F{7d7sdhQ1+cjT;Jur#tt&=t%SaMk0?m#%@%2ZBKq4D38}7OF|2k8SE_S!w^pxhtMEQr{eWtAwvR^VLm(do(kym2JC89R1NkJVO8B@TwvEQwN{e>}C>wl&65qBuvmNI()TgM5d)w-dbylc2w>P$AnfIdAPMgaFE$TDmqgtAuCC5}-cpB3zt3LNki)|sZODh)pdBK+$|Dc%qDoZ;)Z42PMDYAz~`1q6*&_!?$Z?UK+D^P15^kO&DWfF;d1l0<@LFQ%!>RWyhvHdDn1f41CcT8ZM`u9DMAF_yY>=YcQb9US36}plinU&;pIjBYb#0I7o*J*Q1!hMaTK>dQuq_3H~^&VuTM2QXe3|FEt`4#W}=3ye%x~_zY{XQi{f%+Yp$ww;OEK7XMiDYITpTa$)<zwCkFvXQC5ZnnjHd*3+{aFZN>JQIgF0qD5-d;9xU~XsH=>v1Su)mNc!E|uHrhPWH%LAOt>VC87@V1Z?sC8s++!ju5;us;8nJI?Ov@`-?drFB%CFkZI59XGi4RzvV)m|Wa*X=WR+cn5JvgGY$n?D}k83dgBa+VQO3kz&Ei%@Z6)OEzVhYGlnl{2^NEEuo53ohX4UJo;&XmVcnJ+JK(q%GrI^|wcWBO#3u+IL#Dvm9sSYhiG!t_E?<4X$c=<7)MPdL{~Z')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_re_arrange_array(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
