
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import perimeter_pentagon as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c${5T2~<-@6phFtB6~m(frypO1*jH5)cLYikt1bup;a+TAAwo{TU6|VyRz9TiW;g`K+&U>ib#Xe9|fVH2m+N*MNtq)#1=3L4NE%dl9@K=Wb)74%zN+Ncjx^_pKv%Fm$8q=;2)Weda=e!;J-WL)yuo|j<I@KO7Gw=C&_@?5xiBYRD%0>(d;n3#&}s8toaXc{`yQ{{(eaHVE%^;qJJLj2$GP$LC3wW7ePkt4c%ca3xaGd`22j;3OR!KeX{Du$tD^^@J3xrHB}4f=}K6)_xlkX&?~w;B()?_B;oP3GqOYoikvGsKlMFD8jkq9N;X7A3H&ePMQVNl6hGOhI`3OLZ?HjYW`|UUz{Kf-G|P$97?Gq!#eycqkq-k3`Vi<RZNGBVh^p_(&;AwR;ukDDQAU=;PB)Nf5Pn2)y@Aau1UI+|{4RGh!rxb2SrD!K67Ta9Ei#f>5bis?dXif%t3k4=Y6M!@zatQd?RM@Eo0BL5YBr5Do2YXBx{!37(W<O9*K`Y&(NCQ*gw7~`-gYTEs1rfH&8n8c#|DH^-N!9WzVCD(*d;Me3!kY^kec@Bm;*A5h$o9~zMMLqAV;n?CtP+`B51AOdv@b09zj+=*`nIH1S_ogC6a9y8WV)?#=9U1#GabxQ`nTSlJb;yc)>T_vR5o<M?jRv6*Hn~P1}b%cXs!&Ff8qN$m3fQ#I2*rDU^MUz{j>GaoS}o63w+VJ2_?M5DO{&lhZyK=8-eIg^tQ|qt6k<_!bR@-qa&!p3D~YpMQn<#7m0jrZrJ~)(5OD@tlVFh%HO`yFaD)92-{sEM0>bcsg?G%lC!r36d{bx2=W~$$+7A*~Aehg&<~Pvsq>1vF|P8b40P3l&@s-3T7?nk7A&~-)X_e&8Y-YY~FT!K?AVRSKq9<SDC5tia?=uL<Q{#*Mfs9_2gj;e3n%_>p=b%66Iq1z|%8rSpA&GZ*uNh*%QR7WX`s<Xg3MC^-0o~=Y|u#LQJ1^)fPQNkQdpqZj7xiIdj)&Pey<3C<5ftm{ZD3B}go*Fz>nDjllQ!KC5%Dji~-#%FWodNr9kDTE1yRx-~U9mY8xE3z`u;6k1rH@Eg(Gd2rh6C!a3BUH%c8I+FdUE=L7L-U*%X8-lINB5jJRi1*==7nmshv>1@;?#Lc&awJGhd{^u>TU@n$-Zx_oH8_y_GN@KkN-JsHS${Pt@)m-__B#B!3ol4bJ<Uy7&*T{CGED0~9@9w>M!8=#R{tmq^<MER|MctRR!>Ux<Ze2SdGL7tEj3?LJbKOjg@5#zG0<aWq2*OLmmsH1_e1J9Z3gr#<93`L??QE~wNN$cy#RMCt$Ho;=Ti>1c~Griiu1(q1Loh$r}9|nnK2vc@T}PAZ%}yhdrGgx;$-bB1r-RQ;<NYI)yc@j9Z{>&N2?N8ax2cR0>?k*kfh^SLdEZhn<@11xzECV{xGBSqMvXdIGBEMt+9#)rFZjPp<pVhHf&XaH75vr<?Ll6Ug}4bSFWCPSR6bZcgj7_;*#+r(kUqCYQIkCWDzJcp6BTHwiETwPui2MUt-9>1^33`Y2Us}&g{9C`zZ4azIBcryTUw{P9#XW6SGvckjucQ9wv6|GH-$u#T_{r-HBcF(VcmfgQuJba(r{lHKF4O0wz`!I>n2sZC<g|wxtvE8P~Qf<{*!n6=wETZNZE?0}nd~t)f4OAc*oolE^b3E4p=W9r$Nbibl+~s9SIS0D(*DueZf(-)NW${!sU&mF`QKAYdr87H4*@uuM72p)&JMv&JFr_<h2yXcl;UMcyZ{x<+SrT<l8(DJORw@||Kz5P8azuqADB78)kpZJc?}gmla-N|9;9d4b?)LSmu=L%k8Y?-YfK4&Z1%ZZ~Q)_oSk&jGytknv0z`v3zLm=nTqvW!BRRw{Kj|fOFe>hkhOR1woS6996y(_nZapTOaQqwDm{@a~4<f2bRy50PofH@1m})BZ%^+l0o|fF@oH~i9_a<&xkW#a$Lu5u9M>a?@*M7j8zeb537~zp_R-FTX<+q5}x<LUA3NX?^8<lUQdlXcd!9LkDM3q?d$;(KgeK3(ieevf*L_`m0<=oL3<xdT1q_z5X|6u)K43oOrqJk<|HoM&SxNBF>GiwX&*t{B`#YRd3CWc-+j)*P+db3Ez`%vVtMKa3to4;Yu`(7AV|0ChO#%UEZg<q#8=rOc{>~UC#|&FO#')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_perimeter_pentagon(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
