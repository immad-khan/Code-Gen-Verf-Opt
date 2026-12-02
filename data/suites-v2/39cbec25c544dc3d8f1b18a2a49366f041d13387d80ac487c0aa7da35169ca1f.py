
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import minPath as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1EBS&rK{5bd-jyPd>#FIkT;!2AUP`m?_VnB@k#g)cdW=o9!BlcJ!a_)JM8#VS#m{4i?CCTo4QkaAxCy}7yhZS#8j<DX{J4VO1G(7lVjSJ6<@u;qI@8t!P={}|3y_ux$5J@eHcS1X)pj`LghOErIU$M<OR^WK@Qd2=;y)eXIct8U8n!M2;%PT4*nA}(flN5lK>!R0{1k%kiu_wIZyhvv#d&W`yqUq86y7)nmeSH)yM(LhU|ANhe1!UKzqrPJ(~h{M>GhdR%cUa~C_mh9V(_8!>>Ci|)TaATEvcYWod>BxlLxioEg-Un9`Y(<97)^;kEEX%!Jnm*j@9YYJa^3ds-e1e=o20Sdcl6@abCtP{_&N@}i_pCj$XSWmWnIGdWR)N*zm1pUlXPL@b#z!J9y`8+`rFpO}+E`NSPIt{)=Odw49u8gb>46%94}uym?E$sf^Mb7hGUr*JO`ruFtIe&)knEHZ;Q$cZhKQZJsw=b@gn`ggyYpHq_bxX(UN8*$XDba@3KO680$6J^x)!ihJ6A)?_$0R-m7H1M`l!4^nRs=YTyU;iBud@l(4?&6S(o=Yig}F<s2-mSy~@XRx`ibQ0X)ZLE}!S5gF*aSkW0ooLz*Bj##JA4SkvHDJ`rULsEKASkgdeS7a$B<XTC@axo;Y1=kxWj^eoz%E+6Q@hnZ~7)qgzMRKYY)@?__8n{NvXIuRPFN^Bl@^32ef4;7zXI_1qE(T@SR#w3xr0;D1G0SR(30dI?^$(Zdin-S#Gj+uZFJ+CG%AL+rzY+S242E^NJSyp2BpNzMOY(iC-7e%21Z74C_!3Tcec2P_xu-8gFFlR@8U<GLViRNqf?m}6vhFGzk`g?w`;jbTD9xG-Ky4T#wYq@>$up%FW<NKZiwg@6}TjM=#AK477By85gYc;lee(L1uZJ~R*txQwRA3ZQR-<;VR_QjSkv(|G*Y-9WV-+7rwCefPV?=AzI?&;+d{rN&ypK16)!`F_W#x0&huRQEog<H$Aa&otLdUaFn^3BfKs-|X<KQoWtI}x@|iL>*cH2g)w-!%NgA5qUQtqmTSWzNDH3m6u5w*27aXs-uF_bjBr9{F?w-d@GD;y2eHS%dNi5Tam;XLd0HR5{s%RKw5oeXGUcwAI~<M}a0mc*m2*z-hE9Y1QUStg);b??AjUc(;(1L)|%P+iIeOHu*qsP?HlxvS~CJm7OrL0MmiQ>eC5jRg6%lxd=cg!q46gf)WPZvUEhMJZPc_)ONz24~5GZOcoqz>CfgfPZ}L*=UlBpJ`i};T*N`97y$|e>jz>;tmUb}9mJ3<O)dRM2$3jDBn(VL<Ww{Bz+}PB0m<nAWWmk=LsszaBQ3qq&VZWb!xms>%U^>r(a?MyFs5HQLr+rB_0K1PHDnn{hpg1xn7HU2?T`py3vp%<JB$*!cuJ<x3kUi3?^Yd)p<E10N`*^U$b5?J{z0!GTZ&n*xd4nNRWou5fd+Dpe5bfTw$j}?y4QSiNmICr>1RSFslVg0kk^1uhj~bVJe7_o7L1l~zH4T7Z3|*s?bdwHDr@je4IGyc%Q9CJ&A>vXYC^Td31Wk@*H>_C5I9V$2A)t<3;2&3D{$gK79K`f4hSw#F>8inVJ8M}h&~0eWJLtD&oGEJgb#2S{nlf?)FAJf2f35WOP3MAs9d)y@6S*K0O|_PgfHDCmD4tyk4n<96|Yr7#rHVN8{RLgU2Z2mKsXLs+6SUqfKe|E7X=3|5RH1sQu8f{(h7b5!1sIPSccP6sx0dR1#mkfVa}Ig%jp*UR^5nahZ*(CEg(+7E?8K*(dEB@K1vb4sg?IPB-AQbv)b6(M8ySgI5(M8Ehg%?u$_|Gg@xw%!GiGv0_if!R12iAS)A>ds~p8Pa$SdIwQLLUJuP?AmmO?!hG}*-P=bxEz$*X>HR~a{u3`Es2D2?d^Cc-Bh7;Wvy7!Zxi3T3U+JvJGLtzw#riN<GJBr|PP7Kj+Eqyj1d#nd0=MoUKXQr@f!3c0WBD5525Ol8xPYR9Ke9=sPlc-?DLE}nZT><gjeB`=q5%A5h-JXK0Re4(skYd@dmDHYv#^78yX#odPZ_3N%CQ3(L0}RqY_jYpLHQ+6jPD;Cx!ae}{nM|((RGy>lAFxbe-9ceJ!Mi;I<&rQ1;5|P_4G727inSg{3ko}>37)LbAn~+H0uU#?ZKtMa2>kMij4(fNx?t&Ul3Z&6-i2A_1dtq1ivCAD1s8=<zk#l%IC%zy5d=WHMBg{7B{fZ?_VeWI$t+YvPBb8OwX6pk@dGUoVbg>1FCt(FYX<^`XdgyS$B@2gWwtR8lJ|UE!R;G}WZ7CZ0WzLhCKjCE(1V5c?*rrxNwq9>`WOl9DV0Q<ZfHr2Ki!z^S5efGmax4kHFDOM^$EODKidq8=sL~jB6dsdmgf-3C*dTv>YF~(M`7g>y<b0N0*L_#MC@>an~N1J5JTVOe`XdB0RO`ueS;nX+rk<WX8Ojf+|K-e_J;hx')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_minPath(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
