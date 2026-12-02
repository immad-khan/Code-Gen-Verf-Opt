
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import string_to_tuple as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0>0>0T2_5KohnBqVYy0R?y1U5{A-6G9O8aur290P#Zoh7u(L28Tp6FSH(y!CSPiu@A6a)tSy5-IGiL$o}L*4KwMfuCD&q+4Hp$2n6)tSHdo}_|AvQM){4FpUmprl<ZLQfszU(8<dnOc|%E_l1WOk^X3cTQl+?^)5DaMj1YT3Ns*FmN^*@6xx!>FtA~v={#-D+*%fb$I3wmb8u%psuk~ycx3<cfrtOuDt#v(agkg9OGT1T(;U<DNd-bb<4=GtUSyW?;?Eka>asTuF7d`ZE7vA#AM}GOtFJHv0eQd%7oOl(c9b>n8f|3QCn9pjNdKIt6ka#?dkH-YNAbZ~!uq?3_&rRj03p1ByFK5}BxIU(g7+$B1UcAmwa*2{zN-o>fQ#-l#{Kb0l<*SX->&>n0H|3qT#%`thZtwkvntqa!HA<dS@&bjZE9xaBuejopc>kJ`O)hB)NYq@4(S<+1#idZPTi?ejCGU(3{`=kt;<eV0=IXV%>o?|aF5J3(=kDUt^1YS&4<0^xy!zznGmz#gCD$mKqvSdzHz=8><ffq^i(8c3rsNJKcPUw<WQmexO72mzLdktf9#Ha-l1G$0HpX!H6H1;^@=VN|Tr9mWuFtLQ7MUvbq;bPso^i=sI9I_RK*oVgiyshkXMn`4nvH4oKl^5N#k=hf5^M-!8F0bjjC-a4bgdsvV_bvF6u;#4UM_7&2$eElres|D8w$KC*6H}wwvq^+N{@Im65~f?nA!wT?J!i0aQ#gHnG}jeeiwmcfe3sVIUrNQ8YCDq^1@)Ig?#u%0muxHjMz(j18`@|+H7bKeM8+ZWP}V78<iQT;FGHJ;ikT>r&{4Prr>J)<l>(Yau(P1gg-%hT-?Iwml*0a1q(6q2e%VLKc;-sdr^XKM#?wd-8ttlw~TOee5b5oVGGo%)M!RBwF?AQc(P$e2|MpJ=Y0yu2#`@Ar#qUD8)#l@Wvv&%Hl;dO1c5VBb8T;L4&2IR2JW`)esh1hnt1R}t2bGtMCoqWH$vlXyi4M@gKTy^=wRNkFT0Ew5SWy`ZAht#AQE{`nzL$q)(D6S8f;<(9mGga9Y!&}7030cGN$ocTg*vnIj%X>f0PeXs>r%ARS<?5D<pJ5ZkWO*8$z*-Mb1HsK5g4O$W>Wz?qHu<jlBo8jiYA3l}FssmLu+whus8I7Wa(IRVSRv@brEX=hl@iFw={hiWAR66|lV!=d3Wm5x&C;FF5Sj_HX3Lg4sfWK~SvFzDx`QrMx0fOS;rG)QEdl>tUch(MkktZekLsPQW}STpKx;6u2y+$#d6M;p{t&J2C^XZ$zlT@hNc#jWO<0BFrOMxOrSkvUdxj$cXTXnpPUIoayyK{8xqRi*nrM6&_mv&%Wp&<E?b3)xH3)vl|dW2c5EHPX2e-<=3nI&S~oNq}!dxW3pPLo&!c&Od}IqxG$!9ySY%O-6-)?^eJc$xZ-=gUvSD9n$L<QA8>%@P&)_YJP;kouP!i!N)@)$kY$0c6;-u>B)=9wscU(-jZE7Ynp(@vCmO}Dq;PiynhR}I$I3KGS>87<{tqpL6|ex|d*q`Gk?X}fLC{pYc^r$BGy>StIY_G^*?#+Az=c7mk^2r3LW;t3&{^PUM^fQ*<+9RhEXfeaK?uGg=|qw@uoR{~?kBhTPEwm;Wk;7e=-*)Y??5o5{0ZbQAXk9=4MYQS705Lpb3m>G!RRy(<R*{>Ah&?r266|;T_B4<mI9`kECab`mGGj{LGxReE1LKgF4~*HVL7E~>=bdEZ9Qq9w0Pd{0pr2Av!|cTTHCZq?wmU8)kd|Prfe>`+DGVJz3RC3oU8L3>@z<Hv$RdzX>Sjto>Ss<rAL}ro)LTK<A~*iEoPR-pm6OtXyP+><Q#D}O;OQiw>sT!vf<UM&Db~f$YLgR&hco~!ORW2EK2B6U$_u?K`r|6C`39mjM@MXc#gx%fhMu8(`aU_SY)XF60p=q(EC!=NTcc+NzyAj(z*%qVK6SUEcbiZ<>nZ|^PrHY$%Q~MY>Y%kF{V3PDDc#PRpj<ooOhTuIp7nW;HA+CWp*=Tp5iB*Fg_<NqO~eoYi5|bcH9k7pgA9KSNm#LTt8`Jfcep113**#;M;+#5$*=%fa`2ZJFLU0+{UzDZ#~ZCID5R2(y7aia&46KXcM`U*0*dQAbIvtBWxrLjW~xY#-}W<02;%oHoZY>XN?sTbnPUIp_Y(`4dQ%B)gX?EDQv#@f>&YYEXwp_P?Q})0d`)J*GrbqO!emj$_Wp5VG`@>W2RyIE)V^m!(M%TkTGog&yuXR=>H&NLiacE|8;+|^v%-;nyQcbQR&dyb49;)$YPJ*rlDFt6t5{hLu+;@K6`NT`aKknt!!>SSbAA}qQ`g<FeM090`o#h6nEM3ZWWN?O8r^Q-D#fRI8CyDGE%mEGm>fJn~{i6e#ak<Z1eN)dX#C{f!85;RLkY8Uv@}7xWuA+v9xRLV)QG^Xv-p}?JI4s$H6}-YJB4RDQTHi=7GGk>i+<)0$zj')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_string_to_tuple(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
