
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import union_elements as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$~!>%WmXE(BrW^GtMkYU>WUf5@fM}m_sgHxPSy2kppMKasg=tU(jcyTsZI*uw0P#z-J(S0ck$~`N|n7xVqi%>UOo`NwiXpQ(fKeu6I{?U;mV4*>3(iho7RIcRy_bpaf8HEaQkp2N)l(0b8+LBKSCi2@EDMpuEy+&R`BFRx`Rak=fmvD|oIgT0L&8c?4^&0XzcmhFBAR+G7AG08RnBU_i!zjE^%IXE4rSoV{r-T#5}KyXb~A!rq&lg>2hcxKQk=6v;viVT>%3c#Q72aOSj2z%JuF7OQXU)!}9BV*u{}_)uV<!t+M}J^^qgxXsn%34kpCAYx|#&H-GQ3s)|;Z4S%h>s{)tQu$u!^Rz3)a-3f{XViSwAbc;RGPQ8p_L;!KPkRaAV*sBE&L~>;E&w26?*Vupzz62SGrpDGV}n5l1O3a?yB7on=|qF@MO)f#P1Q1Nw%W?vS*1ga^ccuW=|;Sa>#Nq$jxsc))i>z?uh1jdh~Qz_WfHm6KKg{7nYB`>l&Q5kbs3gJT$lx_qZCDUJwHO+4TV&8SEsAFdgCf-Zb#lIM5TxdHPMkk+Ul-~=Zd&eo9E`qBj`z{Ra{9&EXEC)$66j{c?3SWi!Z=pHce<FhDKSsZP3P%^tm?1nhAmT$Pk7j5lk#vHY-#%4<I1AI;{;p>wO0mOKtwpC#XjRRJv)HRys^>=)IF=sZ^^^%bbiWDJ_%H!q)p;?t61isezH#1({wBj8|FI;ToA2l0Kzi2U7m2^3PBrSKEJ1lgQ<IZ5=Dy%$8#)R_+5wL1Sf5{Yp%;(seNAzVYOpAPX;TFjP92u?TCZzPf^cyBt7hixI^r!n?P&xT3}#mKdf`rnydz>OMEwedi;D6RwQK4ib&;$A%xyQ+QU*?X$lxBSSdWur?=vP$G&<dHBE?Q5~BR>X@kUXPIxLPExZ~#G@1C)2Xu<zA3fux5G-&OsrpT9r#sJft$?oVjG)Zm>YPcc-VU}DmgH^%Lp)O_=Ss<Yt-bFhDGy26i<BY6sWV^YZS{7*A_NhW#p0=U6L^})%H_(x^S>Y{_3R_-^d~3u))kDGK9V^eBw|I1J510`B+(#<Osc&EQOSxNXEC{tMO+F_qCxY`mK5*r~D4Uw;9bdY(fK5#kWHM=^m{3?Z&ruC;tp6-4YFmFCzL<3v)bGj3Y&&F>{gvg>`qF{qu7F`(Ho*{rofQk^PWaA#P*u;z7J<Zv*G@m{{S@VZ^z0RFN9Y_}!+{iM`~Ao1|#x<&`4~1L6Cy%FXe;Qd6*LR16fLhI3f4K{}<|4|2Oanw8o=x?YF-4ae(nhhljh$KhN^BHQbfBG5!!tVVc(zBX6tMY}Sd_YU6RY^{`vRGiVm)py-Sol?hVuLf1vuV~bJhI2Msk3%<J%!)={Zj4Tr?oP=p!KtS#(M}dZIYmLJ?+FYRgyve*Q|m!8Wt7MkZHd*U1e+s6@rqVT@tR5*uOFB-w5duVi~Br)ca_~{!L%T$j%E5!%yn`Ra{pOVJgp)Z_8IZHn$q&QRr^I?%Y&)1H}s=-+DNA?Qqa3w6K$Al?Q_NCNx~WD>W#<R65V&Nd|1sD#TpLHE4OIGv4K7IwK1W%y;lr(irbapP-B_OPzp3O9?yeHSNgTms3M?e^^nd)Y?2>Y+a%q3S1z|`=GcEG@zfFxxy^Tn{vffGK+&dEmLZ?=<o0;*iah!ZV_0{tX4gp^uwyp8WP|r%v7~^fZHMb(nw<{Z8CCJuqAP_iOSy%m*s?dYkWUnY9xTX&)i2kw^e-L8prNn9t8SzAxmKH9OVDW?VWM+UUWA2@)f}Ch>QI_W>Q5uL-{Jl=-Y+Oc?PQu#%S>kZJP?~jpBq~>92L!VitY`f7p^f{g(o}aMavfHhzpzd-N{gafY1|*7YHV9#ckDV>8(MloiTS=n;Vy7<9VQMJyoVZr`;YZ;&P^!-byY6d^etXTFgprESE%C6F%1~+kbCwZ`(fs{0HDmAmR0bOR>bS@cavamul#@%(wPPTWOlQvGXbHaN*@fvAZFwaw8`Wc2;b|4cw(IUgzFn+%t`<H*b^Y98p+d*Qjlk#Xshmr+wXHCq6IKj&wjMG2P{q=puPSx)U*)k!9h;j~o)o<NjZ$Be!KC;rnUj%-J6bVeumLpB~8A@sgTnI(zV!^Iir|^wPsCdjIZ!AKRP-')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_union_elements(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
