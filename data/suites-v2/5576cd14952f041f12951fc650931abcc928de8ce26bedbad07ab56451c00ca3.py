
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import square_nums as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c$}?T&2Ae<4BqI+T4`n3atqWA5J^#*0L>|WgB)Dl3;0sx8Wh+9z3eme0dnoVJ@h?#=`*-F<fw;8-Q`S%+~Jb*voZoOyV{xI4EgbANZ<cb6vg-B`zP&x?-ngN!qagCWDH~iWD4XA$P7pcWDaEErZq65fpLvl<r2uZK)wTV1LQ4`AA!7Y$-!|2HcbUTe+^`Vzg@MY{?Lx8e;aqko4qZ8T;S^mAfLLc7LMRAX6v6H9v+VW0eJvY;MNVti5q7QVUJ_J?)pbObfsnwy@n?vrf={}=Rm%K*Am%GaT?61pSR02Fs@#Yz8w4b7rfT+;R3lXdt5<Q&E9csUO27|2)%i!ah)n$n^!TeB{F=5{I|Y<NRTD6$(5#muH*HvbG=PJ*ID#Pc1Z9bK`D*;OP(O5GPvKe&p}`OLgp|-4x^xw$y!E9JD;I!P%QNyttr<3f<68K>b`R0tXOc<_2qLQ?R))uJEp#UBFbD?w|N7<ffF*X9hnCgH?M-sgAy^X9hnEkVqTF0K>TnA|L*P%hl6?V%#xni>PT`d_Du#Bjc^1k?s2@tp%OSOH9%hVFoPb}vQgb!(8KC(F63dexGsiqUH7DUja-9Zwu7G*LoH<#THFlj=xY>O+zdeu^F++;5f<|_;L(t{=N`M6y648%kax1&ncxNQ^hGwZ%;y=xFhlH&L}B>RXO3(rGk7iFmJDU?o_O$##!aIN^jH@AyZ(N|4$If2D*YQbL>Ig#^9m(Maxi&WLYid0`pH=X+3c`f$v0w(L-bXTNEnCcYmS|bktEug{Y}X@;x37Mjc|PRyhiEcHVoO)gKQ#Nm$>dgSil07*NNDWG<SyTOV!-DX9Ak$h*w;5R(-@Pu0BDBjMtyQON(Bd%}={X^javV;a2q;hiu%m1pBheML}lkYm%)m%rdg0ryna)(>DKH3xUlT5i!CicB7!wh<F)eymgs^eNyfgQ=jWKZgq@bY4NA{Rndr)bz&keYD7vsDOc}ngfK^$ziLLP-wx*d$S2{Oz6N!}AmHZ=)_5h|_&8ut@hzBTy$SA7t7b%;V&5M=!(#^P3g$y6KO$R7yJaQhVoap*TuhT@iL0f?Gz3jzOp`KJDZ!BL)1lk~Rhwd3rQ24HRaKslQ!7~JgPogQ#xfs<#l@SV$c&3h)Y=Bo$3V_JNW4HKAe}`LX?i%zScVwJZ%!W*Z%+SA#CR{EWS0gN2_<Ikqf|TvFRa&31m8RCzJ^*#zOQ+_qzu?-?vxC81z&SBVCk;s`z`6N$6S_{cgE|X9D+1hk({t!?qa3=D&F->JNVLDO*;6o=&e=-wHmh(RiTNxBve(yHbJN|42SPz<xAqFu!&h{C-!OPmg)$m7Phkr?a4l^3f-3w`bvCK`vT;JFYrn6!mLKk0?P=;vGQ~*k{oYw`)a^MG}}mWc_mnc7cdFjKALHRS!rm6Y8jr3GA)I#UQA1Ax30C1((Q>*wNG2OGJ)1^;soRh6;dgJ#4Wt})y)tiNZi5=l>AD0<-w843}PjKic1?emw?%+I!NUJ+DYH*X7>lI5d8XLYLh_d6p%TF6FV03a&tP#U->;i-BtD1m3r5^D2AjSubq|_8)nG0!Xrt6cZSok6GgCSe(vFb-6Kd!H;xTY6xcli<z*`YhGFPdwnw7fSy-2ot`PAq=h8b(mQ|VGtbGqNE%Tdpdr7>fr#fRlf5cmcIWR-yait)Vd<mVE!SeXG0!vM=;lhLzbJUtdztXoy?qu3w4ABkL0Do2Fp@~Jh4GQwHBi$6m{AiJmaw)aF$o>LC?J@T29#Y&`2tr`ZWi@WBg<~om=5u5nw(u?LPBQazL_*NaEl$#GofSOe{SbTVLH&@#zvHmkGOIOeaZ{_|O4-s2LDznylX4`h@T9J+YUZ7YB-pxY=AE#l*t&YBy>=heJFPA9_x;r}WBXKdH)lxQzOOG<ZJMB#@~cf|C$CUxX*mkrTBW88Wfej{#;z+gW#au9p=)Oob~BR|@WkFO-sF@j9?SSr8<8yI(=L%(H*)SDiREJm%Z>?PWlhS*2&Dr0*$K_!RLa{Ra->cgozQTgdfwE5CYVWU{X6pNjO%@{e@AYdbNwF+7vPx')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_square_nums(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
