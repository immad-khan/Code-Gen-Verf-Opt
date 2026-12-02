
import base64
import marshal
import zlib
import hashlib
import math
import numpy as np
import pytest
from solution import check_type as candidate

inf, nan = math.inf, math.nan
CASES = marshal.loads(zlib.decompress(base64.b85decode(b'c%0>0%WoS+7~fs5A8B|5NJ~qf5EaUyl9RM46%}<KIBit5No2KYEulJz*;aC$Xh>VSMWPj;79k<TiN_rY2?>yT0Et65AP$s&!08bwGKdqG%085tZ+3RSS?{iQ*N&lJOS3!AZ}ywt_n2>H<sC&)UQDd0?2)P`>7$-vNtz`Inh=d8?5&U&4HI?tsI!`yx+ia!CkY#XWLN?N=wbk;Z*o<E--g`kDEzkOR$qtTbGg-D@3LPexBA(q?6)cB^wS&3(&A#J+(^xqs`TGT&0Q!Ha;>4ymzK(CZYv2vo==2LiI??DpTo=84C}02y-)tcW<#%*E|pDvV&OuyktiAE`X*YDZIbQuL5oY(GTFg8ZbQY1!wa*#bcmJWX=&25cs41f#j_r))(iQ30cBwXixsXh?3vLCXY($~MVWk2wOQlT+Wg_Q3Aq;5a<g5#MVh7t+`Nuv09+u?GA>+qvy2R(Vw+`TCo2VtR#oy)<>H*h<t@0&t5>Yj4KkPcG|U7k&znhul*?69pRHUj^WxOvWkT6zrWQ!4YS8Dka;36x)!n`50idD>fOy$v!3<y!=NGG}uVV@8QGdiPdz2-QvE*?XZ7Yh6NSkm?9c|XsVKcE%E!Wf$GqH4afs6xRmM+k5lh#-P037$3KAG_O28-P_wFEtC>MV51(vmsoSyShsi$ttbE;Sq4aF$oR!k95AFhR?QIj459WP~LL>}iH2>7J^qOOu=eCV~u+Nk9hIDP#&VT(KaUt$-@ZfZ{+Bz;fv8NPZY0pv<$36q#;ab$@+jPlpR&+J2J-8a3&+-(;!AY7Q_17^6CD0^TXk=sQN5zk0RU2&KmM_x_mrZd+eY@KdmoiytUza)!}w5jmH3(!56FOFbp=GWHs^vcST_1jfTS#zT|z*??oPg--$4*3`Yc_$+I$?ah*62cWfBqDYBX8RnvmGt@@Tq9%duLNsv`z78BL0PpftNsmJg464xQORTD<j^&wZ*+<`A%4b`Ksj2%twbyAMo>5XWc9m_PK+l-k@CaI}gDlC}i*lV-kMin6EIG`QBfQ%lu7Czu@&rqs1WL4qPp<xySo`{Vg{iC&OO@?oMNhM2qas@+Y_ySbvOJ-Iob@s&UN$1XCy6^3{Ph_xoD?-kUki`x{z2h8g&zgDWr>E63N&&fMP-_*i_pHAu5`ys@M-MhJdiQP!+C%Oi_^v1VJJ#G?WqdWyxa#ag?5`%Bh40Nj;>0yMN9g%OV4?C;InCBj{#OEq`MkY9fRbXI%^c5nL+P#Q8y==-r#K_5W2Sl9I+06($xI%zg-e-ZA2*&EK5lMbl@Ft%Iy7^H7fsNxm8NiQL*%l9%JR8r`IyXSyI2T&{xLgZ=_Gl&_+x#^%9ua)9mstFSxJ6q>P2@yxUt0;mQQNH+l=aUFg+)#nRJEAPJS;WB4`x4Y2BUp)JETClmKJx>WTAwVTOnxc3HI*w9M`-7{xsF||^2<rwCatW%kEv>Bn`!gSb}iEjuc(fL|pCziZzHMjw}n~-a<e&hq18b2I6_UHEpUS2k}J;R0wcbSRZ!&yUt--aA{mo*fDuZFgN%&HoonUTF#W-x~xy3n#7T@yIFF%M1PsS^U@LP-mo$AMRZwQ?>TqXVlV5{cFvOQRxvojb30PZH5UZNv!X3O;2vZU?sv|8I#GTry?>K>#AV7KMct2P!xi1DeJ9(tsN5z(=<`Z47F1qUvc;{mOlPVKvzBTXD@SJn}9%3l6KfYCWTDpt@v_3f|Tv)TaL<u}CkX*pjFSk#RBzW&#7F-g~24!S8MMOnLX7N$-JGkKp5l4YGs{t)vlcZzC1cRE8Y3^9Ekj@s7&WMn`JuB(xBq*{C`!p*td~36Gxx2g%ZE)O8xmaub?ui85$ho}I8^zes#S4Z5>4b`p2As>oIvG>W;dFn@09;<d?{qYGR*nQ}HWC(h2!myJV5YU(9W-F$wgUO8nL?rl!A5y=hJG6z9p25L~>=#6i*CuArBn@U|q`nX7Z!&1=0xR*Wu@z>^=oFUGCjqUfIuWbF~=(6oABa7(RL!U!1eNDLAqZL~VIt3TfgEr78?BEJyb~9udlS+ujI2JZ!qYkVcR{;np8HWRnK7*a|%WQEad2Hf*;h0*Q1s`maDqPG+jeSKW(kLx1QYVMB=-9;-yK)X)SnP_N6H62=c-2v)Yt5W+ao%EhU;+gayJGH}o^e!km>1yyA#`&Tmuk@p4QHz)XOUwPI#z8zc{A@b<g~-9o}J34U9oO3U$<J9&$psoBs|4k<ZOsXcO6>pncq-ixv<&__&@b$7?NhbxPAN04|n7&^OBjFzI^z^v6I#O#cv)wc;JeAaL-HVBQt&F=yYZ2<dhQ#7pvElqFA~;HQR+m&n|?8A`l4QwD1r*955yWsU2u^oUg?@J8!;rc4*o0!W8%oh?n~Z9lz}Uoi7JA|Mfzyr{0TZ>CWgEx>Eo4NNMm4uvL0rX>XOhZ;trg-OxRbL1G-BNP#BVBJ|Ie;HCYY05oTYB4c;5|K|fAO)neDTfcnu)7@RmwnB37+I-{3-`AH;FFSY@w?>Wgzx98<{@WQ*HJC#v{cllnD`D5-w?P0pU6S3c9-eplO`*es<zV->eOa7O>6B*sgKAK(exjs_#@1ya&nv*e*ARPf<xma2r=qVocgW=^4nG52v)aJx7%9flQWPIIdMy9pG+TjJ0#Zo2<vqNAMeNu@bW(m5Xc@bD)xOJztLd(9LhS*OPf=$j_T|OD0hl-<od')))

@pytest.mark.parametrize(
    "args, expected, hashed",
    CASES,
    ids=["case-%04d" % i for i in range(len(CASES))],
)
def test_check_type(args, expected, hashed):
    out = candidate(*args)
    if hashed:
        assert isinstance(out, str) and hashlib.sha256(out.encode()).digest() == expected
        return
    if out != expected:
            tol = 0 or (1e-6 if isinstance(expected, float) or (isinstance(expected, (list, tuple)) and expected and all(isinstance(x, float) for x in expected)) else 0)
            assert tol and type(out) is type(expected) and np.shape(out) == np.shape(expected) and np.allclose(out, expected, rtol=1e-7, atol=tol)
