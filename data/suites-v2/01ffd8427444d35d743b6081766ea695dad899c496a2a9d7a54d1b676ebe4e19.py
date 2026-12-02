
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import extract_singly as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0oEO^Y2xu=maT-WSP&7eCgIV>D5tNJQqaK^%2mKLSspiOC@z9)khpDGF+IFA^_aR74~>2#O!z#z53nqpT#TIVtEZKj1O9n4^b0U-hKBr+cbqx@X=_p5{=Q*Iivz-Cb2(Ro#33dB)f_@BG~4zx|#75eIbu4be8_fVZ`vtp;CnqQeKgVG}@2Lmom$kmA5mqnf}^aA?c6niw8Io8Oci+BzG~x`VTkeNjhFt_xruKu@xPui+NSMh+X!YrVs(l599&Fo@BUG$$liW<Os`gq`1^X37_IAw5E}P770~guzzaOOwX%{8sK(=wgvV7%RdAGB(K)%OaN>8y*WGY4BYgDz(?O!0);W!G}pn6kTH_7_}T;ny%k=5F($omnL*&v?E%5{{t4W9Xscu)idYjVi&{q9jZmE7yha7jfvRNcfHHVi`(lFJ9V}mtu7yE#M*H!fa?L=0N^G7Hv+gBz%>A_1F)FnPuV7_giS}SYfx&@LAYikXZAV^W@`?0omWqaLlLmCQ^Gn5+G$OrX6+{k{>nt;aW)&y(v!nCUkHB0w`CutbqdT1vSCr1#>mCq8Z6hgr{@T!=O(z=JV;Tlc24+P8;8vVfe;9UKp+GHp>o)F0Jsytb^tp7+zQ|}0Jj6!3E-}zU`@GVMkG=2IBjWT^H0(;{NXDI`T^gFppUWD`OJu2Rb_-O3aauI(60nTPw1S@iQdX(IJ}41#8GuYh?_uxP+JlRbpmm`cW;_yrVDRUa+11<*hZXD6pA-n0+?HmY0RwS8Ovok%te`%3K>|vtPY>*(2ZpC&J(*}(<1jHBN@Y7vvskg5ae7J(#R$9QEnPaRr0-Jyc7SI5yqlB6L2xB7Pa#Xkpz(Ylf${+4{|&r_jJxK(IRkAGz`-)+PHYw?BT0eL}QzHd2(-h0+>Y;qZer_k)^dO7q)^)wZx>Hf^AMH4z}gbFhBM-kYlk|06YlbAt~Ym0G0tf4B!y}kEX<~K%--;b5(0q9guqxyLco@a|_iZl@Os4pHX`#UC2terd)iOUO}S7L1~_wg;G$KmX|IF@wO+Z5k{p5!OJ&SEH{o#Q#04lDK`e>I5+0vJO$tYfF}X$1+WhQ3?4oW;9zQ>$fJ&0>x5+)I$@Q1nY=2Bpgd|ynbC5IFj`p?mi3W&rNfe{NJZhdGutqyYJo?pL!r<i`$i*E>x!wKa_VxzsN2L)4DYC;_*6_$ESO|sM8N;`ryWcxPv?HArNWkZqOC+ILuy2J#@C_R45vXJUwQ&)sh~{uVmpJ~IZtCdYI3c6xj%CzynwHN1z}E35X8kkjEJ2TW?&15=?;^~)4eIyi)Q@fwow+5I8HK0H9C}|`C0^t=Mjbo&m~2Wi-E0{PjzJGm{%|aC##V1=}6*B65?T$d0NQcQ17KnLdIR=3n{^D)eU|ILC%pzs$-Wq_;+MCv%Ly`m!kZJ;be?n>ZeVKSH6OAK8jUkoSOu70Aphl4~q=JUS>AV1M|K{WGb(;V_T-El(^Sc(XwK_#i7kd+VaaG%5OnibYVOm^F(DRk>liL(mv+MiOi&&!t+;B!`Bd*$Sam30Nw!bDuCBhYDVe-w!?K|hn=XD*l=#PU5TJjEvlpciD8C+EJmf!T_2i%ZECKGUBh;ChQ{j52(qzBE@S<MHr7yfeOKHIY}l2~o7DbT751kUsi`0*BV0Sm%#$bk1`P|foJSNYo1sU7Q|*rBjwowcwx@PeXRV*wi315EWyz!L)3ve%vFZ6NGU=_X{QWj1d!dUuCQ$N<DJcWCOWf6*J$>Rv8$&jYbF34)WO)T`8=N8p(9pd|NXqY<jJA+!i$l_P@Fi9AvOE^z<K{g=W%Sfor|auKGehp4Lz@|Lr;EW#+ZZ!_np3c9;n=e2RTR`pqp)~x<$F5a4;h*^x|b*_s!m{zurk+qoZ6x+XJ4(#O*d1@zOPead%DD2PK#SVWLSx-KUH8;&P^3KES~;J<Pbx~a%==S)|8JNHO0NgD#Mpxid8M_)qt%7U}6f<V`6KfljHF?$Z-u^02@iUj(iN@lcda@%%x*O+(~efU2fr}4YS-LM#{+*skeNF2uIdiJ_qmxfKLIW>n%tv4&5?CMj0xZct%+dyIIM-@N?G|Ec%uegJNe!w+cmo=1GR?tO}%Hmv!WXi;jE+;3R;xl#Y-mCzHEn*en*YBW=YV8<XO|*XZEsi)+tbe0*bcb>qe8r{DWaqqqL}YrJ&#q~+MIV{0pmOB<v5ms|h5<&`~4qn9q77#|w#-WdH7UOKXV-`=Isnf~(M-Ie<{tfvJ`2ZHH9FdYb{1Hp74m<|NffnYiiO#Q7ub{)Xi08Rn;4!}16z6J0DfbWZ}n=%r8WPAaGox$0E9y#wIMB+&PF}0UGcPjsKy@Qa+Ulmn7lL!u}sWDI?VaZz)6HpGetmw!ngFia5d7+h0DwL!O{LSmnDcQ@^A{O*Er+}K{ouMXBsDx6vb0bR!<S9U^o9km6>^9l>$&fXHFXcZE?^-|p%(mUi$D&Kawd@>#-vIpTxJXXVr|R-27DLz~GinbStY|K(k}#?^Y!>-vbA+J}&IC?dRJ;ELp>19x')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_extract_singly(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    assert set(out) == set(expected)
