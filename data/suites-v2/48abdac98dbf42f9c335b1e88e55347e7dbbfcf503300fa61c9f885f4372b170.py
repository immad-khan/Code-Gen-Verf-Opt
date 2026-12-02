
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import even_Power_Sum as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${TcdrVVj6u&Liw$K+3wWWZU!lV=|ic;+hOQ9eI`hpgyys8u^6woRZQM3}&ZB7(?CoW9)l*BBXn;Ns|wwTQ5;>^@-s9Q3%%+AMxZtf9{D~<Pj-?D!$<af{co!|ML^L@QHy9k2FjJin+{|V8<4-d&8h++zfnnnT=42e8Q0z;xBSywv{(j0zxr&9weQ^xan3isR#W8N9z|A_t@+{>jwD+6*oIz6B8vZvn>L0SV(Q~xM!tSMEzkA}sNN0@|{H622(Uy;+?*5mg7sZnIjWI@F4D^V{aq{EK2%OCb#VSb))f<q#Xx3<v;FEhf?VSUndcgDx;Qu#Fjyx)Z}<erpSTHBO+dJf?Xzo0HubsM5<Oh{qKO?6IcrA3Nafae2VvvETP4e*$VzrAM=`!H3X<UP<c1V{2l7Wf?jtbS+}a@U@IH4ZZ8;_htA{-VGoYp&)=kvkzRsHi(t#X%}s059EKx_LI>%P5>6>;?nGdv=0G-?f+<<TzK~*|DS**QmoY-6(SzKIMFosm&FYEte|xVp9&KL4WP#el~I@Ncm1yh_dxH#u6+i9p(H{AA@p^P}3%hD)PMSB1uAfqZyla0i}m*8|!$s%8~ZI^UX9du^-pNj;!7b6=F@MoF*6SVGqro${7<^^UtLsr>lHS?1XskQpy8~spiv77YnhSPNKL1&XU>_osC_N+8?tIq+mNOMiEWDZq`t@x7%CREyf~7U><ryxvA$P-M8ZBi@wI^@d`}Xu(5@U@Rfj*Q(dQG0WSbtI>3JwZHfzRkVrd@e9Q+Qh5gnzqC|1Mw~&)#-Glomf!w|+ISb($n4Rsr{3i%kBYeB`7Q#7^GxKy2+NxBTN0m3HeBJ)spOW{cHOR5e*F){>FP9!i{ct0*)rSyLk2-fHKji>k2x@%s)z?vN3Dg!=wjAS2vIHs0m~9KO+I5g={M$DVF}A`PQI)YK<^W!VDmBw+bf|O`cA0flHfZDXjuZaX*e>f~23}74NNZy0$;=FYf*apuPazc(@SUb_%~98v#A{aYj0f<TJ7`-kWMyQSb=V9Wz@6rU>#uMjCk=K~w!vysKN1x5O|Ct@7;|CzrH7EEpgJKq&+5mD28-X0)v<s#ZRhh!W&qv<IQgP@oDW?0L32t!ZB%ot4(lfcCghzMIOqM|y+bkKn@q>FnXziFAOrA5yxJ)q;3jaP_YCuO6z>Gw9;f>t8Wd<@GD$m=)yz4{l#P@9dEQan^+ZtFDPKHkx<or%&*&%-Vk(n?-Qtx*A+J`T{i17E#!$F#=JW%<he9d9z?r)lV@LvqM0ph*Y0|*9*sOx*>fp-Q*jfD==6`g*O>Jc$`h~q_xkE5eF&ujxZKWD<3^D`j`16JqT@K&FBRI#eunFcv`azOci{APE_f6uNgy`DYN%4Yjj2M#&oL)0#yl9s77+rC)GVN}>+B-<`1>&Jxx_Zd+UM^A`ss)!^<NCkYkT(jqYzxD1Z_PwPZ;!Duh~Kg*$XsZqeT6D2L6ufka5j%9R0(f8Z8f`aRkxul%T!rG<_{X|G$ckms0emK^b+_Tji#5^%@<|d6H2;VykY#lt%2=zW^rxMM<^9kE*_&Xk%A(0H@w!ED?Zw_RdmbD$~lOud>8JZp5Ke-2==Wz&pua)O<Mt-`Zq0k+)q!pG>lq2nLBY^R;cg1B>ND~w#NXuu0i2%wr<Yhe5ReAa0stIhJU?XHr`pYwK12A?!b@|xCgc<PoTVF;GVyIfW7=5!>5e1?a%sf?#NMjdD`vaNdRXx^6`@A6ZEV52DJ|X#}1uNr4;$PR|`$}m*P@1rQ6b3)uVK&LzCoOi%-e(Gt8Y+mGoJ&TZuW<29;I!D+@({+n~!$Zcp+|z{|sr2a$8!(wBWFs`y`j8HrN')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_even_Power_Sum(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
