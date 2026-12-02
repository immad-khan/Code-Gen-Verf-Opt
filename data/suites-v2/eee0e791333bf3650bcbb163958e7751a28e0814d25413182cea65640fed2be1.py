
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import check_char as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}SATW`}a80{_XCMGn>U}!Cf0uoH(qI3fUJfK7<Pw)iN(!Dv`xWg#aqs<c%NaKlT-uPeLpWr88$5DK2$4Sbxq;YK@f0y%}d_9@gYPHSgNu7PfEfPiKMUW2Xb@|Mv_V$BpswN-nUiKU}2yAJ1Fw-OiMlE-^wJnDo4nCd5u)vFaB8P24{0QMT_>O~@uU@}-`|kaRkB6VepTA7#(N_he&lXw#rJW9mh>v4t+|ZRUPB`10P38FPU~p|9uH=tDWV3XY-Twah{f%AU+4X}z>$AUp!gUO8@~{x}n;(s5w-ei7#VMCZO8<6Q>{DXi@iZ{Ho|>9QKiA@UJybXF#kvPd)SXZ@*%<}nqvsOjVh)J#+koo0Tbg4loCtypKnHp$!6el{4|ksJJe^2Tdcp1%(4w8t1io0!f~-e2K9l&IYb$e#+2ul(=~eUmW3)k}2N~)`YI*SE#xln75@!V2Mr#FgAeo!|)Xc)djG+0A5HRjavS)<PiKL3A@GCxNgi0xW+Os5we_~$gidI^3=DP57F+bONybRlbi?nYqA5Ag3qrlFGcDOrL$kR!42Q?UHd8BR{4-h|#5xJUpUbr;2#`_Vwp}CbQV(>iR3l1g{dLzk$S0*`e*A!SNEv@QM(C(B;O961AOBU01)qK($**U7t7YaxsQY^B#$V!T3Vpg!@tC@NX-d3cy-M9zfeIZC8)2UxtYW7mjt3qB2ifr*-f%u9JH{Bu3cRf2nc&({lG}$6K>ZRDDpa4X$OnA7se6|=A*1CXz1zr7QJo^6s>Me*iYZ;O^f!5`8L=U08Ytx*e2e(9!%m@{SjU5|`StVU-gQ9LKJ}ow-wE+8CM2Xs(hN8hZ%p8nkuTZ+d=q1+(OJAfc&u$3QydJ<i^T|F~?jh&sZFWneHX|mHpgs&baQ1jgUrYy_n|x2D28&)Ul_d21iuy`~eCE6zlcuKB6i}dhqKESrEG<O}SYza2W5il{<%dRFz{*31?B)&&f?m=CJX}CFi*z%m1=JiBjwzWl8Ek{USy{3IRj>4}O8!_8FG0q?YWnvNxK8VO')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_check_char(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
