
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import count_char_position as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1EA%a7AW7|&*32t=WKLWm+HDkLfnfKWN_l1&%0JQgSmh>MeWlifJ+#z{7b547Uaf1|ukTo9t|oeM|qaOkP3B5?zHpdc}RWbrqiIOFly8E12GCNqvb^F4mw&)+xBn`$bRIzIVk0(}@W?Oa}2D|XZ9OSacJJ-?7&%ycK+eKYg9VnNAvr$J}CW8A!TyPI-%9=%>tR+{Vi@`A3ls#&cqH7lF-%Ug<$29{-`lhKOZ3HL9gMx#_x6jiO&*4LZOe7;=H<#fGR)HJQts#e$5G_BFt*l0E@mCen1eQQfmbiL8&{Y;f*!{~GhTCu3_c3=4SB{Zt7YPwnwv!%P`{yL@a0@9Up`OIRrJLB#=gE|XHW2N<tvRbKXn>D@OXl}KTCgvB;q0@g_Ixk&VzIf^Km6fa4uK#>v)l|?y_a$cA9ZPNSZhK8#IwSbl4PFWY_rR3(WcccEx4=|=^=5q2JNFhrcK`Y-OoXLUF50%Oo>_rYO>3HSoAQJNrI41ej&tbu+mfjVu;spj{>W9(HnI&*++Zk>?2TU{7DTYweDa@-7LQ(35fpPZpknN1fE(-s!??>$TO(MX6=QS|V*VBou{fYbADMkmL02RgsqV+Ka9+H^_^)Rc0xC9&P(-x;n3Trel7Q0W@6eG+UljH{f<Z4f_44sac^Rmee_+^Y6sQXjdhV+eG%L2vLo{$A<!vIBln*D-_lD<u@)2~Dq_M<&B?jy-6PnOm!!P+@d)6XEGjfCj6MjERw1kb6d>)<%oVi7U+)T1qEOYk>`2sqMU^TEM$~-9a=tE(QISYV$vcD-wI3hjdI$2~dQ9u%4WhVy)eo^ujENS2vsDSZfK=}|YD*`gV%J+hBz8^;^lKJ8{%yfG&{7`QkOGMcmd&+(4i{#P8?KPE1mVW}>fI3k1qi$ifTksv`X7K+fPI)0c!WtrJ{S~hD1jIbcByEWfFwB=dk%$0Tl+Z<lo-~=4cyFMKu|^D6XVId(50UT03Oh83bk6bS9%md14F`XiBf~czYG)x8Qcpt<qN<O83$*wzf<WJ#8TN}&@-cKY-Npog#Dyy^@ro@qRihWy3dNEJ*N-t5dhUbH99rIoR{n7PXDAd<#ejiH2}4_XHqDq8A5I7zd%dsM^V{uX%u~56wg1RjbaZVwOGZW}8ZGhM4=L|XVqJ@ev~5}9H9ug(cQL^@jGIIBYdiDuje*^L?#Y}DiW|;X$bf#Z8BpAh2rQ||Xv16ZYJ~ih)m5BUG8urF-piJWe#Sg0EQ3HgC5~dmsc^-JLX5Fb)M~_E1UFntfFD9EdJ>X%CkTsnFgqDh81}lL--7_Rmd3hN^26{HGR!P2VEw~wt~~ZVY+o(XLT8A&PaJFK>yW;W3v80$2SbuD4*s5tp<$dWQEp*v=9MCaGp3d(^Ps?7OuB&n{N~=o70Db$wltAiSekplt6hH4fG=B9<1*B~b-(@YVA1g~_`IEo3Hu7uIHet=kTsjJU!aDnm>Jc*>LI1|D{n&68c_E0Wfk&X%VRoYO_`!GaBW$s-5p*bVg6T$Z=EZcVkK=vf5aR<$ce)kQiX5ReJIj6Z6qd0@Z%v?|0tx5yl~=U{lH<tjuG$vjtJKt#(}{SJ`ABw*C#k}P`%Fd0?^!7TqXna9U{cpEqvc*IDN=9tM(#{Qmj@i`zwc81BbcB#{s3J_zzQ5?DWua_|Vii4kt4XCxbzYQ)dl92*$hx))3Sk`IlAu-ICa2rE1I?8=kH?03URzx5Fh4iM(%@QT~747x?+*<^')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_count_char_position(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
