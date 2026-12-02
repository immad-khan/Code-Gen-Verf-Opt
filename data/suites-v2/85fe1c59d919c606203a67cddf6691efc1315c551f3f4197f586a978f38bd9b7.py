
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import extract_nth_element as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0Q*NpBoQ6z-m$#mhKE!!{Cj)ImfrAe$Qpmcuy2NU>Oy1d<SzOc+avY|lVt4EV?eZWaQBkbn!D*e)O;PW%J}5eSeiu^juxc3}{KdDYXkz3S?&?ipL;@TI1z`qisfZ>v|{S#unx;q4R#|D7q)c7NYJWM%VWx8pButo6E`;M|})cp@B|S|qLZroX(>=>;w5KO6Q>pWJNqdj4{!+v^2qVBoQEU}kZpwc(%GAf0m?Yind`&`UfRccK*utW8P)69Cf#STeIjDUc#!iIkzgf>|PyFff(C5?hgyrgZq|-mv5{mMDEnjD5&h0$Gx3)RH+Z_9u>Z&v*R0yDPzcK=NULW8u)$(N<^0KfZpUcRqLo`cDF!2nVb8w#cdv9}l(}+z%rUM(YoTr;n^(Sljd$N%xsfa4H%IPD88C*q#OO0d4@e5wTrIY`Y5EA&ohJ18k!(iQFQ71_Ejnw%sNr39UueI!s&PT3*!RAais*;)r%1Lfs`wy<ZgsF<jgWY2O+x&?t}vq0Rf%i6M(6_ER39KiTqykl4JAa7d@1-{m;?t}?!FV|@$K6j?20zV(X~RQgn-=4H~7NJ<$<<7G-Q%gAe~)}^SaY+a!V9E{XUwXV=OK*My_MXe?@`<rB0+zxODz?}ehjZ_wjDrz9#k#Z+tBAs^|!M}rlDYsEJt>uv#(~E?~*_`mG%CbJyWTl$VEy$*YAV+KU&GahbrQJ<6nr$}n{{ADvPIlS#dia<OI&O+MMWa|0FJbVCTvp350*h5^u8P*~KpvIFGiLusg$fA`fy{(FU=*rLIn5@|WBSwg`h{jQ*-!-yn0K_oD&`lK_-$4FHeDon2mrD_ath#dYW;~sn?InsTG6?20?QV7OR=)FkG_urz&(dN4saH2#*oA|+1?IlG}p@i2bUqjCFVvBOg$d8;$4}ioPeD_D+^!v88#zD&t^n1JjKKqlQCCN7PN|ICa2mj95!4$R`I##3C@CEuCqR-3aV>17*B>F!6SD8o&<Obsm0znxkic7GEOmZCggAz0eS!%08ax@KA$yehS8$9=;qluOD9&&rWzW*tWV#{8cmOh>y@#wGMp1~R7vE>CL8OQ1x8aRWU1_0@*VZ)Yk~4}h`bH2%_Lrp_mvd>ZXk8D9vJ<sP7ezG8QPi0hf)9gJirTV06Q|r85*yq<~1VLv`32T8Fu!bc&IptZKpq7HQ(Bjgr_NBlwzGaAJ~;r#)|+i0lW<GN>-!M`O{aihNL!dvo^ez;`qY0Z$3fAkMJDCH>gT{Xvk-W`p<<x_&UHFj47^QZz4&1f+D8YVlL_}Cw}{*3r9s^epQ*6Ehd$m@g_XtU|k(dv^c6>Zvngw@D9Mc0Pkt`u=^Fx#8i{=|31J603QN;1n@D^zjSUx8+vn;)a>l9rs_Z6<R<{1VoS?y1mf9^z!p9;*n*AwZadh0e~u3op4f(Ezvg((c8qB^_oH9ngViJ$^q~jWn-q6hU_z5VMn+)DPO{hMvlTFLW@Pi;FdD;)*M}O`hwSeVc&io(w`OsxfQp?9f0NLph&m6GV{tb|06IUCC<RZ*$QDMcdu1kxEC-TZ8|s$YFbq4$1$y{RL~(?vePlaYhkOa}71NBb0WKl+$Xt%46V0hYe93k)Y9*u-Wtl>MX83E>M9`dpP~H6o;9EBO9l-YhKLBiN&MeRCTTz*q&1;UdaL(jqch~z7;3t5e0e-=P%KKPl@$7)F?@5uC-`;V!{XZ8v+tCKXzC)}v$>1Q`>p)tIO?=%Q9@l~-C6fbE=L%kt_sOI3(|NAjO73T&6eVP;j=uu@2Jkz;9{_)f+n8|1m3KyS#8iGl7O2j_#1xKPJMSe}KPMgYJfX4vn&Y72jB1QDnfuF3O|0z1*5Lov@7Va_%f@0h{SVvkWkfx7$w-sBXQ~_JE1V4D(3Uze>Bd7trt6}^S0<<6GS5X8^;R9nc)cyU($A`1Iriia!P-o{<``A>?QXo<=wFml)XH>uNggT5!?QL*<Tg43C%q5g3V{9YXcK;Zv(Wujn4F!^zFjHAl{CVcl_Zp|8h0g#>?(k(0j>eK)-@F(<ZGlMkK=#Zz<o}tsDa2S)uq_y@iA)~<={Gy&@8}Qf|%kjZR(#cBvxxGSY23Nrz<Vn+Tq^jt`*j2k-)}y#s#M6L&@iU*xaEO-*6+vyBUYVrT+j)8u6w')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_extract_nth_element(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
