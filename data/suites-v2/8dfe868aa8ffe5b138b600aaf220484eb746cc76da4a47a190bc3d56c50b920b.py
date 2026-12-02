
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import check_expression as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1E8%Wl&^6b&Jws48Ve8`uFtnh_GT8(!U2s>7mHrBd;bWl%sWDo915kf0dD7w{EqSipkcA?*1B*4R$$xifR;87Cx=s&&)xo%=j<?s(k(i(0KlPxeowzj~)*LX$8~qWz#4S{MvPK{>Kq2!#=e6IzP?s4<x(l73N|ey2Z7*<u{VA)!$cC2Vj7%3=a%fB>P)$mL?3yU%N3(yQelCk`a;@cI<;1~V58N}%jbt*ni;+eD+nQpan*u#s6-&hy5%pc-8;gWMUboa(F8zcq7mRIW4$6e>P)2o6SwKEiAsSSU1_amn`+I{;PyQ@{e$GKY~DgzDX6#y#t$Rd)acURczCaUId4^hI#ytG_do!4w{HGY(C(eU`h?J!W@4S;20+0LFl^6k&L2Urn#DN{LgMygl@<uf;@j-75ge6+$R9UQUhig?ZoFaRL-V3OCU3x#6G+vRyCGshsg)(^c8S?lI@%;xGZ+iu!4&@+^^znz`Exb@NL6moqVE8H8otX{}FW)xPyYmAIiW<WRjXdX3KJ&NH?-`Zj)$lW}Y+-d9-3EF+%P-1JQ!7E@zuce}+((|GXe;E?^fVNrADqG}I$&FHWq;ovFC^$GWUSJA0JS31>6s{n!dSl%^yum@=Ez&LD@?d`l#$c#U482@d<7|ANbbZdkt@J;D2gA%M3Gez)H#A~_xos=4!8O!of8!g?JQb;@5YGDXc1gc<G9F`T1wq>R_y972Zo=zVxF~2WBo3u=NHk}C}j+MfSDXRo~)P$CA<TnN#$!n7(uY6|D??kI#WhHE2>jQ0{BNZ;n6@H^os1TdAme9z&ha=v3S87&!xa(Vjw$?{yHrFoZOM(twS`bcvV{}x{MtIcu@E80bm?QPQUG|u8OA9P4E-LCf%w>J`46BE=6e^rvf*!=Zuya~f_=12rHujR=g67I7Pvb3>Hd|GMZNURr0-g^drb5UDyXKsz*`=k?&JqNZgC~u3!iN@b8Vn&-R`&^%aZ;^LsM}6H$8jg9IPHLXpYlG+^dTpf2;17?l5JfHl3!+QBRf~p*29MXU*@9DYSc6dcrsKH<vll$@@fHM@nyMZ0c0gkxw0S$TS1!w_%ED&IW}5ha7{jfsF(>)<^+*gmT5m4KheyYrq&a3IKa+`T#(3Q&_3dhJ9$8X`pg?k#pU)3%VOfRo`WKfGT6xrPl?xsol%KTT6`>5g+OI*q$a0zT-T~}qM@QYev~T3Y;z|*RNqXjogE@e_T)3KN+uFdJPEH-s-dIo1sW+lb3bv*N0_p^x&>NlD2A!UHoNy-&1F+{c$&Q{6gL1C2jC!|*_|Nx14<?qvj')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_check_expression(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
