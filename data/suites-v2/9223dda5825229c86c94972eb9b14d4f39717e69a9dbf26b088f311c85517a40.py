
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import replace_list as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1EAX>46b6~5Q^Eq-=fC$UYj9jMFNmZdLgOBY(|g!Z+iZAe>7RqH~V#C8&5>}ZnMs?8$79}pE3e$Yy6q9AreDIl?f*edwJ`U6OyAeOj~{y>zXmd6s_Ipcd~&fJ-~bKeV6D>ac$&dmAFnYlA(&Y78eUyd(DQFL~4yr=!obfrz2F^~jE8AugK4M-nAO27fQi5zP5f&d@_1OjvgNCg-W01*HY2mvdizfBrxt7X#cCG}cr0~?gq`p6`xPxt!N3^26?s8%9oXIiB_^G9b_%KOCZ?7}oWbE|Ua?EL)VGGfGOKn8(q)b&e_MyI3Hx*=sP8#1ZX!vut{Ia;zk9*(hW0jCS<nj4_5zlask6~jPA?DJ!pSt+$lFIsbZg-e54jmZQ2{^6C9wO&_0D(N#f2Y?I`*wsNCn<ltN6Fg&jFxRpe&9x`Sfo#!x%-upxu5D@bWCeWY&?B}1nE~=xdteVdoOI-21Jvm=fJ^{6v#1rzT1x1FOZ2Q|a)JtZlNyemv>D0u5x76ClY(L5MhP-TbtA-$lXOdzarxk`b=F#T%FPE=ov4v!i9cu`ajJJT7IOA_sIxJ3HsMWnW`#XK$a1xKg&IZKCkjJyC~4T_cqaJ`<y*-*Vk<eayg0Ql!atiQQP3*Q9ax%eV4qv%!?R26bWx?2U(hB~;)P&MKGj)~5%X7%#amm+;=*iQ%__FD+A1H}-_AbR@wzsZHQDOoQL!o;#|NroZ&t-Q0C^Fq$Y*~sQx-2p<hkis)I-vrmch0H*_PJv*~MWh?>=;BepdO-N@dUPh4x?NvO6WPvUmTi5O+!kR$hF5I(`x+E=cDun{(uptff;j<(v~0;V;BFxd_;c)x=zqG0y{;78pa5<_Py-T;GFP%i_|`?FA-bWs;JM=A?#(V;kmN1!Z%@`{b-bO?LDz$I+iu1HT=}4r@#1CJJ|xkDokwQcyH%PNxsqgc-Fatt+Sw8@!T6uo0OXFq#=T)4Z;Ub%t*!?&|RQ@JpSWB9{i=6b9}jv<+AxjZH-~idb&w#|-zDsT>ID_d>k7+!KxUn0N(MhrlSZpt&kulGfLC-Y-l%LY?Q^2ep`tqS`=G9nVvkS?rlA+bzm1t@7M~xps;grw7vWm%@n~Q-`SI>R3-?yCR;*Zs68+EtTGGa)K-qYpgw|plT8LmSX-PLAw8NVenueIM5#V4*(okOY~xMjfX-cH)s7r%{lBKa5TI#eoH!L^+FC-HfC2dqg>!t<wDbj3*8p+b;HAsn$ljH*BUuN0Hogw@#?ak7<tafS|JeZ$?ZUFkULxgmK6QxVnvd|VE?&TkwANeccC%i*d|o1guQ9&vN)4zDPYkKr**}^0V{mCfIaH5ieYqOwfb-<ZXh3*Z-sBb5~gXbD`)EzS9n8QqEYv6hzZAYh#LJ08FC7$7J&uFTj1MIxd(F!s!Sjb^5T42>?pI-iqYb^W<V@NJkTyOyf|b&Su>&mS680o(v4PWX~)$&n)kJ1+}d4FJo4WM4_-CdSiAeLlgDnIn3`<9JW4~H;AT)+90v9XkfT_JYizNscYz+K(QxrRHK=jKb|#`zb|~EFFfUd*H`>MKtw<imnSX;Z^KVq5HyNTgM~>|4zb6hjFxhl-4@}0+#k!dY*tv9JAZR=DmJrZeouI&=SRw~9t_u8#-Em)_9bRAx>pJfjCLW>A^SqY7-8B!^<Ccd}7xH+K7?6pJ*vn2tL%+MS*Va_6c$>z*z5UNrHdm-@VB`u@pmN1KB3&TvVnx0y{d*kgp=u&xLC_0nsyO-1C<77i0&=%S@NOXQF<q<sd*p5m1Y9t8VV-X>y^*mi@7@?_z9SdU%O#F0ZFZ0S-iT+9dzgl}7mz9pbd!R+(H-ebx68b))-{~Zn<tX=;BFDfBfMJS?*sCFDt-XS2Z4O3$PDVc0Xb>@iy7~wkGZj|C@=W1;RW{vv?V?g0{UoVF1CQJCvGDPq6Y~rJ_hW^fqVkXpH!kx0sCnnpTY8Hfn7HHC<81y1n&ON18ySHqbv$+U~#_-j6M8ZWCx4S19<?*7hI4p0{K!Z;P2^c4vtWLYBbABJC<^W6OsGUs!o)tYI;Zw|CfRN3Xrd2`D^L$OJ|XwuLJuHAm7CDw>aqA`cqX^$Fz4MPA4e{A5fk84zS-v_Is-K`@sGH*#|S8ME7~x>CslFUU&SExF4k)pFbm@ZJ|MNelXCX+E8J&!fm)t`PCHV7E~<)3y!s*U36&iRSUgVxe<T6Hd4(R5kHP74*w)dcjub?rxu-`DV?9&bbb*z4uL4WpTPdzOX#IJez7qaXu0TTIHB*)hEr(=8li980`3I4W&RWx7bE<$dD5EIri=*Gq1q<u;xC~S;#a`_8pyE-UJf58`EOAETVNjo@;j9O9#|I4f-^w#(iGWA`Zz()YfB%00QQeS{)FW}14}CFAQ&m}Fpwse|H46!WM)O}z5Be5TYO1uEMmUsy0F{~NW6NF6#(h?LcF?`OK){}@n3rTaRd3dd@HB!D2pdi^(9$C)22RaQqq8fX`m^~9W@^QZFkg$pvnZ|Z@l<uT6BDjBMqtN_e*O`Djs8FC+q&f>aw>Tcy^NbiO7E2VS{M59ghQfBGMt^pFmnb{>26V2J)X%?;@pi=Cmn2;T2$O>YKU%-|4mu%a@M)Es%O|BRw(UoL6dmC)<swCw>1Cnx-djCvC~wc9O=t!gmlWi0eR6;`F2)!|}KWND@OCPX;9@FDp<P&(L_SsX)C76x*-8@$Oyc{ldf})Opv@1UcK$L<y=Efd$8Mr~fMhQ3!{*b0AKg(}p|EEA5HQC{apDPHd_W*ahJZX>52fRj6EJ+opG@HdI)xa2qU@YWMRK5zA*TX;b|iU^A17At(;>x)CTo!?7e_#E->Cuoe9)HStX71=gBy6xkJIt@$M!io~c*L5x{z$76k2ZAgb#4=YnfTxnP%QYWhGG3j(t70-e`Jv)Y@&KVSM8e+nTN@qg(IS6~M274aCp07`W{~ey~91#i*{e?@Qy}*yKT~f_ijrT}rW#3DQv!U)BeVjH}R@kUzg^gyHnOx6Z8#uiS16{PsJ;gW@j(I&L6g(IR4z$M;0VOlDn6M(hccud-JNjQWcFW;M$EGI3?f_&fr_Ry{b@g2E&N`5-K(^s3KMz=SV{m?)au)#iG9VWMxd_o0bMz&#bp-scqR?6RTPXR)u^Zihmu5EI&RTQ5!=6Y9Mh(nAeh3QWb6=K)h*v<}<rcvt)NPN==muQo7c6dxx)6FLhW#sOuXH7r8?pXHfVx~a?ju~0*SwQ2q&8Got#BLu3>~oX&rQ{#HnKVU8kmY#0l8Kk5w4?De7%vocS8BqKz1qk4FtN8xSKK?srvexb7YcrX0`50^v<!hC3-)2Fc2JQFaP&G0mq64cUfiNX74$o5t-?uL9H6ageh5qXXtNSPLQD5t?o!?x}CMg?xS1P>-UR2^E1mk*LJNvkUZ3X*(8Q3`MW!r`s6PN*T1%I)#g^VU%PAnHHVL?w**ai1+bFrow-i_tPnc}R|7l6Z7^@IiBq?DEfjADatDyzK=$C0*&7=!q^>#S6!sG-Tk1*$z)wlbSga6-euI}U!%q)b2Lo39|2F=#<)^x3ulr;_36b&DbtVqR4dmnUt+?Je+S0eN?JKUasfb1q%a$>Ay&SaOhB|Qr`M7*5u8);nNjMlckdMo^a%#W%gCBh^&87b@0UgIZ-~WmEc)c!zKdyZV__~;X33xDe^uTIQyuKKG0d^Sw15qqFoB')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_replace_list(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
