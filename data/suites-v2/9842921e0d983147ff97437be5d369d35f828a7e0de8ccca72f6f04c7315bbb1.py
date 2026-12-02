
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import list_tuple as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%1E9d#oKr8Q(p-=P8evR(xPV1eC3ySB(je0Hxwl9&LqeAK{A0Y0se-dV71Bw!q~AzCa~D5}zdah>Av038<i8)Tq(KXVk<eje>tDxe+x{F>+Aj{$|h2&Nn-=k8}3+wvB1}yL)Em`{tW(zWL^xZ)Okda~vn|4!F^u=|%)gbwCHu1o(hs0Ul~LSS|X)@XYXvp*jO0L-np;)dodPR>0E|uhkY+;}><oC}_v8WOdfbsxBLXBui%lP6wRHyTgt`y`urg=#{4(0)eL$(8^qJS4hHtCgQ|DrLYkz{`~Y})oDW>q2xqy8CA%%)cjHl(2m<JP0dyTR_kIc4*j{_?!nN%c+bq-(Ch6SEIm6ao?2wbMSq6=h8|mB&qBi|D8=6TJ=^2blTjLYaXEV?0Od?!!k!~bk5@{cD@)g)G*>x7A_%IqVd}M6KcjX}q%xZ5r7Td~u-==WpB)Sv+k11-zhPs?%z&|lq2KTA8w5T(2~^JqKo{&3mA*cCUlxbnuEBz797oj?t9=>(6JZGxA*g34;RX3hSY$7>7?9pDI}H#3)~da4ispy)nZfMrp75~~Z~N0_51!Co7n8L`d#XC7rV}T^-9$6)0VaFM&X8?t#O%dfFiJ~oN>fDSGiZUVToWU2n%C3R#l@4XMsyU^CZU#MME{+;4bF-4Rdhi4YAz>X9zV%3R9)A^%+f+myOKHerSZ?Ee5%tI$&=z=t6@gRH&MEu{uzy6=6m8FDiqPK2>)QTLfszRj@9X5)n#V^uoAO#9L?#))XiO}Ze>$v=Yse=!1;i6fD0;6uqS`6GCXyPRT)d^m9#9o-x5s=52{Q&sAepO+KN5Xg%Rld*sG+m>;ARtWcb%)N@-3nS(0nn?<uQ-(M`m(V9kTYzRA_zzkJthIIL~m*d2P?7WzYf)3xjO5B+WHyIZ2=>=G!RT?#U`0US00HaWW4J86ha(omY7Ei7^2DF&JED_L#~6yq;91`6tFq?5_@HX#^n25bRr1#C<4v->^%D&lhm2%#?aI>42H*QboEPE98no8n=_q%5dmOc;mS!@<a??2%><Fg9!3t{@Oi<!;bQ(-7x7n#IB#^x4b{f>y}-AY=pZxC*cnFax++W!aF{vAiq!7@=0<(3Feh7ph(gH5NfTHk4V%urltJ_4So;&PlI~8nx_2N9)B%I^nveO7=?9<#enQcWgcp`dSE`>Ljyva&L)FHk{&aS-uV$Y(F?%2e=+^17HDgqoYmB)P^!FJ?gS*6c62m0cSTS!>;%K7HjWiO+zeX^-8sZ9>^YtH~PKaJ|2m`2~=+eyajNpnLZf=Es%dJh~5TxJK*+7jCCR#)oTlzeMd41?=;!0dBEP4Z?2=7?{?H>CK)_mjE44;><ta?X(%Z5PK`ZpE;QMD!0)|)_W|Ay_yFL8fIEx^SIT*h`caC8^exO=7Mo$0-3ihU0X_`)2;ifR=GNnYdDx0bF<-ZYw%EDNJ_ZIKN9!T`1o*JKQ1VH@r*zYwIN~u@&5U+F4Jg8veTLSgb5<xeQbTISeik&J1AHEEkFL$C7s(MTu{hrA7#7F-9NR?vf|H(z?2Ee0d0|#_PI(iwLv}wO`v<`6%Yd%{9t1oD_^MGUY5(OGR7}xzwym_ozUFXuCEH+Mw`%Dd1})iESD4gjQ5ac9r;jXsydZe&o1pj>;M<NiWvOX+Qj(5n*i=>|Ir|-M6r~ul?;83{6Xy*fa)B&r0@@yETrQO~9@LM3PFUi)R{YQ}5ZHYWtiBKU0pN##9|3->8@9#grcR^OlccnV7ROOP0i=$jekx1V<EWp}y0(a5m9WlI`*IRAjK_k;zvIOf$(Xd*&%yW?fL{WB1^6}KH-Lu$2OMK=#2iZ|yzA_@p#B};5x}E>-#hy1T(cNwb}ool7HO>UsOfh6@SmW%(`g)eeacw<T769a9$)+Zfck#~JmzR?-;t-2F_{L<|Et0=T*wH+Fz_NEo<Az9DMf}2wdVYM_Bgoz8SodtU-fn-&g$yZ-K(0T!RIR>rnT#J_BU|&JK!IHCjkF+^gVG-f?XEzY<rXa3tXNA3;|C8{tfsK;J+$+Ic&<x>)MhlGP{wrEqJK5=As9lXs)X?4>yW9Tvyv4)S^e`xwcJ$@0Lu#na`o3c&y<f-_>-nhiakGwrf9p(pFZKkz**sds6~Sc<V@03yJka^W`WAa5Uf;z_BS&Dz@%1qBno#WtcQ(sm5teLRNjua)|e-z{Vz?1ia01dmOgf9m$&Pc2=RtRAco18S=fl?>Wv!MZ9VlxFOw~CtlTXj2wH3dVxx0wJo>%3u@wiA?bqX*zvTxq&qf_?ud4cg*G`AH*`vzaT{Kd*-Nu9zA(BZLBfC1w2Mb8@WrGN8|?Go%yZbVlU$jNq+G12Lrb#1s_gzKn|QJ-MLfk#vithdcWVC9CoVR+>Uh-!tf=oEW5uZ-j#6h{;ceT>w0JFbb+;g4eq5&<7FM12C2`$am>_!*pO#5*ce*vMJELS=SNd3kDr&5|zM6S9GLArALcQ@ai9izqmg7y2y%fT{4DfPSPcJXqeVBOg_?xv(&PD83n6x!+OSFGJX*6fDm#UoYY09vQbaOa}nSYkFe0xT6rgSFv6^U0l3+8jS)wP^c!nJUx&6CUc3MAezb~el}?3mrW|C;Wrm7QC>q3dhe0C7e~0wR8a^;`&f9^ibyI=}^h^?+9bE_99IQgVu$Jw~<VsHg2v{6j>L+#_z|cR<OYueOkx&$Y*7Ml(KnpMOj(8V(j;!;=&j8EiXUogR*iPL7M5jI_CAG>_F{m%t=11#AFp1Z)Dl7H}Eh^3-zTO7)no9C|`qN~*+ECb>kOv0{#<{b)Qg@uyt)Oe<#>s#IrNTy^ugS*~Ned{nyCxaHhN>(W~#m0am+hU^O0dYfz7>J`(sxf)`o#oOZ*j=Hi1VOJj9&`at~xkTj9vg$v4ski}>7U%|UmtOzPv&IgFKK3kAhN2uZZH267H`DFPMA}ipWV!#%zMCb!Md-2tOy(-UPQVP{YQQya&W5gOE29RN^{r|qAx$FtyRx&$yCL%&U=LtE<(^mc%quezUFl0AnZnV@UTJtJjuLo`xEG_g53nC_9pHMv4S)r}jU+~-fg(EhaL%W?b#@cj+zhw{@CLveUCjw73Q!M_WPu?WI7ya8vjwkej^=yQ7w`Vk-uoYS(vg_r@O|-=3b*cVv0Hg`cAF_WE5xGvKb*ci#{')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_list_tuple(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
