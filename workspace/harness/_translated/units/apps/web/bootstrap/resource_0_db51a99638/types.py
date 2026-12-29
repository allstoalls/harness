# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
class Type_resource_0_mjs_t2p_switch_break_27696____8fd280084b(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f3237363936"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_27696____8fd280084b._empty_0 = Type_resource_0_mjs_t2p_switch_break_27696____8fd280084b(0, ())

class Type_resource_0_mjs_t2p_switch_break_42067____920a16fece(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f3432303637"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_42067____920a16fece._empty_0 = Type_resource_0_mjs_t2p_switch_break_42067____920a16fece(0, ())

class Type_resource_0_mjs_t2p_switch_break_110303___1d0e2a2773(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f313130333033"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_110303___1d0e2a2773._empty_0 = Type_resource_0_mjs_t2p_switch_break_110303___1d0e2a2773(0, ())

class Type_resource_0_mjs_t2p_switch_break_109524___2dee2f2f77(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f313039353234"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_109524___2dee2f2f77._empty_0 = Type_resource_0_mjs_t2p_switch_break_109524___2dee2f2f77(0, ())

class Type_resource_0_mjs_t2p_switch_break_155623___58ccd715b0(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f313535363233"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_155623___58ccd715b0._empty_0 = Type_resource_0_mjs_t2p_switch_break_155623___58ccd715b0(0, ())

class Type_resource_0_mjs_t2p_switch_break_156400___83bcc04087(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f313536343030"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_156400___83bcc04087._empty_0 = Type_resource_0_mjs_t2p_switch_break_156400___83bcc04087(0, ())

class Type_resource_0_mjs_t2p_switch_break_185122___75dee7da9c(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f313835313232"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_185122___75dee7da9c._empty_0 = Type_resource_0_mjs_t2p_switch_break_185122___75dee7da9c(0, ())

class Type_resource_0_mjs_t2p_switch_break_227854___801d2e3f8f(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f323237383534"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_227854___801d2e3f8f._empty_0 = Type_resource_0_mjs_t2p_switch_break_227854___801d2e3f8f(0, ())

class Type_resource_0_mjs_t2p_switch_break_140897___4015a273b4(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f313430383937"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_140897___4015a273b4._empty_0 = Type_resource_0_mjs_t2p_switch_break_140897___4015a273b4(0, ())

class Type_resource_0_mjs_t2p_switch_break_171986___f877e78d92(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f313731393836"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_171986___f877e78d92._empty_0 = Type_resource_0_mjs_t2p_switch_break_171986___f877e78d92(0, ())

class Type_resource_0_mjs_t2p_switch_break_189013___cc3ba61278(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f313839303133"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_189013___cc3ba61278._empty_0 = Type_resource_0_mjs_t2p_switch_break_189013___cc3ba61278(0, ())

class Type_resource_0_mjs_t2p_switch_break_203995___d112c1d4df(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f323033393935"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_203995___d112c1d4df._empty_0 = Type_resource_0_mjs_t2p_switch_break_203995___d112c1d4df(0, ())

class Type_resource_0_mjs_t2p_switch_break_224189___e70253c495(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f323234313839"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_224189___e70253c495._empty_0 = Type_resource_0_mjs_t2p_switch_break_224189___e70253c495(0, ())

class Type_resource_0_mjs_t2p_switch_break_255882___775c2c0cc7(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f323535383832"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_255882___775c2c0cc7._empty_0 = Type_resource_0_mjs_t2p_switch_break_255882___775c2c0cc7(0, ())

class Type_resource_0_mjs_t2p_switch_break_289078___e2fe1e71ba(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f323839303738"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_289078___e2fe1e71ba._empty_0 = Type_resource_0_mjs_t2p_switch_break_289078___e2fe1e71ba(0, ())

class Type_resource_0_mjs_t2p_switch_break_280485___3e4ea2cf91(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f323830343835"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_280485___3e4ea2cf91._empty_0 = Type_resource_0_mjs_t2p_switch_break_280485___3e4ea2cf91(0, ())

class Type_resource_0_mjs_t2p_switch_break_317353___7af82e57ec(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f333137333533"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_317353___7af82e57ec._empty_0 = Type_resource_0_mjs_t2p_switch_break_317353___7af82e57ec(0, ())

class Type_resource_0_mjs_t2p_switch_break_1612435__e23f721ac9(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f31363132343335"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_1612435__e23f721ac9._empty_0 = Type_resource_0_mjs_t2p_switch_break_1612435__e23f721ac9(0, ())

class Type_resource_0_mjs_t2p_switch_break_1603842__da18988a76(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f31363033383432"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_1603842__da18988a76._empty_0 = Type_resource_0_mjs_t2p_switch_break_1603842__da18988a76(0, ())

class Type_resource_0_mjs_t2p_switch_break_1724164__3b32ed2ab7(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f31373234313634"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_1724164__3b32ed2ab7._empty_0 = Type_resource_0_mjs_t2p_switch_break_1724164__3b32ed2ab7(0, ())

class Type_resource_0_mjs_t2p_switch_break_1715571__6c2d41c20c(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f31373135353731"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_1715571__6c2d41c20c._empty_0 = Type_resource_0_mjs_t2p_switch_break_1715571__6c2d41c20c(0, ())

class Type_resource_0_mjs_t2p_switch_break_1768450__eac464e387(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f31373638343530"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_1768450__eac464e387._empty_0 = Type_resource_0_mjs_t2p_switch_break_1768450__eac464e387(0, ())

class Type_resource_0_mjs_t2p_switch_break_1760988__988666d1eb(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f31373630393838"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_1760988__988666d1eb._empty_0 = Type_resource_0_mjs_t2p_switch_break_1760988__988666d1eb(0, ())

class Type_resource_0_mjs_t2p_switch_break_1822525__0d37e605a5(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f31383232353235"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_1822525__0d37e605a5._empty_0 = Type_resource_0_mjs_t2p_switch_break_1822525__0d37e605a5(0, ())

class Type_resource_0_mjs_t2p_switch_break_2235936__6c1e8e1bd1(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32323335393336"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2235936__6c1e8e1bd1._empty_0 = Type_resource_0_mjs_t2p_switch_break_2235936__6c1e8e1bd1(0, ())

class Type_resource_0_mjs_t2p_switch_break_2297160__4e5ab7bd66(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32323937313630"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2297160__4e5ab7bd66._empty_0 = Type_resource_0_mjs_t2p_switch_break_2297160__4e5ab7bd66(0, ())

class Type_resource_0_mjs_t2p_switch_break_2365447__4f7578a6ed(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32333635343437"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2365447__4f7578a6ed._empty_0 = Type_resource_0_mjs_t2p_switch_break_2365447__4f7578a6ed(0, ())

class Type_resource_0_mjs_t2p_switch_break_2417823__83685367d7(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32343137383233"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2417823__83685367d7._empty_0 = Type_resource_0_mjs_t2p_switch_break_2417823__83685367d7(0, ())

class Type_resource_0_mjs_t2p_switch_break_2421239__99e4598366(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32343231323339"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2421239__99e4598366._empty_0 = Type_resource_0_mjs_t2p_switch_break_2421239__99e4598366(0, ())

class Type_resource_0_mjs_t2p_switch_break_2444783__d161db2217(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32343434373833"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2444783__d161db2217._empty_0 = Type_resource_0_mjs_t2p_switch_break_2444783__d161db2217(0, ())

class Type_resource_0_mjs_t2p_switch_break_2453945__3461795d9f(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32343533393435"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2453945__3461795d9f._empty_0 = Type_resource_0_mjs_t2p_switch_break_2453945__3461795d9f(0, ())

class Type_resource_0_mjs_t2p_switch_break_2458968__c755e206d4(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32343538393638"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2458968__c755e206d4._empty_0 = Type_resource_0_mjs_t2p_switch_break_2458968__c755e206d4(0, ())

class Type_resource_0_mjs_t2p_switch_break_2525768__bf162a0169(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32353235373638"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2525768__bf162a0169._empty_0 = Type_resource_0_mjs_t2p_switch_break_2525768__bf162a0169(0, ())

class Type_resource_0_mjs_t2p_switch_break_2580009__7bd346be26(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32353830303039"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2580009__7bd346be26._empty_0 = Type_resource_0_mjs_t2p_switch_break_2580009__7bd346be26(0, ())

class Type_resource_0_mjs_t2p_switch_break_2584930__6f6ec20686(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32353834393330"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2584930__6f6ec20686._empty_0 = Type_resource_0_mjs_t2p_switch_break_2584930__6f6ec20686(0, ())

class Type_resource_0_mjs_t2p_switch_break_2612672__6e44de7f5c(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32363132363732"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2612672__6e44de7f5c._empty_0 = Type_resource_0_mjs_t2p_switch_break_2612672__6e44de7f5c(0, ())

class Type_resource_0_mjs_t2p_switch_break_2617495__127e71856b(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32363137343935"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2617495__127e71856b._empty_0 = Type_resource_0_mjs_t2p_switch_break_2617495__127e71856b(0, ())

class Type_resource_0_mjs_t2p_switch_break_2625714__bd2541e139(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32363235373134"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2625714__bd2541e139._empty_0 = Type_resource_0_mjs_t2p_switch_break_2625714__bd2541e139(0, ())

class Type_resource_0_mjs_t2p_switch_break_2627800__52236899fc(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32363237383030"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2627800__52236899fc._empty_0 = Type_resource_0_mjs_t2p_switch_break_2627800__52236899fc(0, ())

class Type_resource_0_mjs_t2p_switch_break_2756473__5873c9d956(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32373536343733"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2756473__5873c9d956._empty_0 = Type_resource_0_mjs_t2p_switch_break_2756473__5873c9d956(0, ())

class Type_resource_0_mjs_t2p_switch_break_2760018__bc04b771b8(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32373630303138"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2760018__bc04b771b8._empty_0 = Type_resource_0_mjs_t2p_switch_break_2760018__bc04b771b8(0, ())

class Type_resource_0_mjs_t2p_switch_break_2851231__08f6524f70(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32383531323331"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2851231__08f6524f70._empty_0 = Type_resource_0_mjs_t2p_switch_break_2851231__08f6524f70(0, ())

class Type_resource_0_mjs_t2p_switch_break_2852938__5ffd5a1fd0(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32383532393338"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2852938__5ffd5a1fd0._empty_0 = Type_resource_0_mjs_t2p_switch_break_2852938__5ffd5a1fd0(0, ())

class Type_resource_0_mjs_t2p_switch_break_2859716__c97ddeb9be(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32383539373136"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2859716__c97ddeb9be._empty_0 = Type_resource_0_mjs_t2p_switch_break_2859716__c97ddeb9be(0, ())

class Type_resource_0_mjs_t2p_switch_break_2869918__2616d8a30b(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32383639393138"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2869918__2616d8a30b._empty_0 = Type_resource_0_mjs_t2p_switch_break_2869918__2616d8a30b(0, ())

class Type_resource_0_mjs_t2p_switch_break_2925556__b40224baec(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32393235353536"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2925556__b40224baec._empty_0 = Type_resource_0_mjs_t2p_switch_break_2925556__b40224baec(0, ())

class Type_resource_0_mjs_t2p_switch_break_3113273__ceb3ae817d(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33313133323733"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3113273__ceb3ae817d._empty_0 = Type_resource_0_mjs_t2p_switch_break_3113273__ceb3ae817d(0, ())

class Type_resource_0_mjs_t2p_switch_break_3302646__f8150a1479(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33333032363436"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3302646__f8150a1479._empty_0 = Type_resource_0_mjs_t2p_switch_break_3302646__f8150a1479(0, ())

class Type_resource_0_mjs_t2p_switch_break_3305194__63fa1f670e(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33333035313934"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3305194__63fa1f670e._empty_0 = Type_resource_0_mjs_t2p_switch_break_3305194__63fa1f670e(0, ())

class Type_resource_0_mjs_t2p_switch_break_3328599__222eddcf84(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33333238353939"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3328599__222eddcf84._empty_0 = Type_resource_0_mjs_t2p_switch_break_3328599__222eddcf84(0, ())

class Type_resource_0_mjs_t2p_switch_break_3330051__65e026ddb2(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33333330303531"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3330051__65e026ddb2._empty_0 = Type_resource_0_mjs_t2p_switch_break_3330051__65e026ddb2(0, ())

class Type_resource_0_mjs_t2p_switch_break_3330391__cd02072468(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33333330333931"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3330391__cd02072468._empty_0 = Type_resource_0_mjs_t2p_switch_break_3330391__cd02072468(0, ())

class Type_resource_0_mjs_t2p_switch_break_3331595__00987af8a6(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33333331353935"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3331595__00987af8a6._empty_0 = Type_resource_0_mjs_t2p_switch_break_3331595__00987af8a6(0, ())

class Type_resource_0_mjs_t2p_switch_break_2064450__f819e216d9(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32303634343530"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2064450__f819e216d9._empty_0 = Type_resource_0_mjs_t2p_switch_break_2064450__f819e216d9(0, ())

class Type_resource_0_mjs_t2p_switch_break_2440622__96acc406b9(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32343430363232"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2440622__96acc406b9._empty_0 = Type_resource_0_mjs_t2p_switch_break_2440622__96acc406b9(0, ())

class Type_resource_0_mjs_t2p_switch_break_2471301__6d2670bfc7(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32343731333031"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2471301__6d2670bfc7._empty_0 = Type_resource_0_mjs_t2p_switch_break_2471301__6d2670bfc7(0, ())

class Type_resource_0_mjs_t2p_switch_break_2479083__bec90340b4(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32343739303833"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2479083__bec90340b4._empty_0 = Type_resource_0_mjs_t2p_switch_break_2479083__bec90340b4(0, ())

class Type_resource_0_mjs_t2p_switch_break_2934360__6bfe7b1d90(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32393334333630"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2934360__6bfe7b1d90._empty_0 = Type_resource_0_mjs_t2p_switch_break_2934360__6bfe7b1d90(0, ())

class Type_resource_0_mjs_t2p_switch_break_2934802__ed695c4301(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32393334383032"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2934802__ed695c4301._empty_0 = Type_resource_0_mjs_t2p_switch_break_2934802__ed695c4301(0, ())

class Type_resource_0_mjs_t2p_switch_break_2951199__af43c70bee(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32393531313939"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2951199__af43c70bee._empty_0 = Type_resource_0_mjs_t2p_switch_break_2951199__af43c70bee(0, ())

class Type_resource_0_mjs_t2p_switch_break_3072848__d237bb1788(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33303732383438"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3072848__d237bb1788._empty_0 = Type_resource_0_mjs_t2p_switch_break_3072848__d237bb1788(0, ())

class Type_resource_0_mjs_t2p_switch_break_3092096__4a2b7c0f44(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33303932303936"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3092096__4a2b7c0f44._empty_0 = Type_resource_0_mjs_t2p_switch_break_3092096__4a2b7c0f44(0, ())

class Type_resource_0_mjs_t2p_switch_break_3145138__2b78667831(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33313435313338"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3145138__2b78667831._empty_0 = Type_resource_0_mjs_t2p_switch_break_3145138__2b78667831(0, ())

class Type_resource_0_mjs_t2p_switch_break_3173578__8517a9ccde(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33313733353738"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3173578__8517a9ccde._empty_0 = Type_resource_0_mjs_t2p_switch_break_3173578__8517a9ccde(0, ())

class Type_resource_0_mjs_t2p_switch_break_3174561__b5e0a1dc4f(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33313734353631"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3174561__b5e0a1dc4f._empty_0 = Type_resource_0_mjs_t2p_switch_break_3174561__b5e0a1dc4f(0, ())

class Type_resource_0_mjs_t2p_switch_break_3180957__472a4d36c2(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33313830393537"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3180957__472a4d36c2._empty_0 = Type_resource_0_mjs_t2p_switch_break_3180957__472a4d36c2(0, ())

class Type_resource_0_mjs_t2p_switch_break_3183890__72c8f7dfd8(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33313833383930"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3183890__72c8f7dfd8._empty_0 = Type_resource_0_mjs_t2p_switch_break_3183890__72c8f7dfd8(0, ())

class Type_resource_0_mjs_t2p_switch_break_3188190__73a62c70d3(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33313838313930"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3188190__73a62c70d3._empty_0 = Type_resource_0_mjs_t2p_switch_break_3188190__73a62c70d3(0, ())

class Type_resource_0_mjs_t2p_switch_break_3196512__cc89adc15f(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33313936353132"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3196512__cc89adc15f._empty_0 = Type_resource_0_mjs_t2p_switch_break_3196512__cc89adc15f(0, ())

class Type_resource_0_mjs_t2p_switch_break_3265448__840f35f6a6(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33323635343438"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3265448__840f35f6a6._empty_0 = Type_resource_0_mjs_t2p_switch_break_3265448__840f35f6a6(0, ())

class Type_resource_0_mjs_t2p_switch_break_3485775__bd4ff85f16(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33343835373735"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3485775__bd4ff85f16._empty_0 = Type_resource_0_mjs_t2p_switch_break_3485775__bd4ff85f16(0, ())

class Type_resource_0_mjs_t2p_switch_break_3491564__4f449404ef(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33343931353634"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3491564__4f449404ef._empty_0 = Type_resource_0_mjs_t2p_switch_break_3491564__4f449404ef(0, ())

class Type_resource_0_mjs_t2p_switch_break_3495875__a3fc98110f(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33343935383735"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3495875__a3fc98110f._empty_0 = Type_resource_0_mjs_t2p_switch_break_3495875__a3fc98110f(0, ())

class Type_resource_0_mjs_t2p_switch_break_3519769__a46a624b6f(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33353139373639"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3519769__a46a624b6f._empty_0 = Type_resource_0_mjs_t2p_switch_break_3519769__a46a624b6f(0, ())

class Type_resource_0_mjs_t2p_switch_break_3521054__5896726ca8(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33353231303534"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3521054__5896726ca8._empty_0 = Type_resource_0_mjs_t2p_switch_break_3521054__5896726ca8(0, ())

class Type_resource_0_mjs_t2p_switch_break_3599297__08ad80e660(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33353939323937"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3599297__08ad80e660._empty_0 = Type_resource_0_mjs_t2p_switch_break_3599297__08ad80e660(0, ())

class Type_resource_0_mjs_t2p_switch_break_3641039__9e22ba7f4d(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33363431303339"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3641039__9e22ba7f4d._empty_0 = Type_resource_0_mjs_t2p_switch_break_3641039__9e22ba7f4d(0, ())

class Type_resource_0_mjs_t2p_switch_break_3770764__41f87a4037(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33373730373634"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3770764__41f87a4037._empty_0 = Type_resource_0_mjs_t2p_switch_break_3770764__41f87a4037(0, ())

class Type_resource_0_mjs_t2p_switch_break_3837111__145691cb89(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33383337313131"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3837111__145691cb89._empty_0 = Type_resource_0_mjs_t2p_switch_break_3837111__145691cb89(0, ())

class Type_resource_0_mjs_t2p_switch_break_3828518__34652cf432(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33383238353138"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3828518__34652cf432._empty_0 = Type_resource_0_mjs_t2p_switch_break_3828518__34652cf432(0, ())

class Type_resource_0_mjs_t2p_label_break_3888613___19f31ccabd(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f6c6162656c5f627265616b5f33383838363133"
    __slots__ = ()
Type_resource_0_mjs_t2p_label_break_3888613___19f31ccabd._empty_0 = Type_resource_0_mjs_t2p_label_break_3888613___19f31ccabd(0, ())

class Type_resource_0_mjs_t2p_label_continue_388861_e70b3e9c1d(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f6c6162656c5f636f6e74696e75655f33383838363139"
    __slots__ = ()
Type_resource_0_mjs_t2p_label_continue_388861_e70b3e9c1d._empty_0 = Type_resource_0_mjs_t2p_label_continue_388861_e70b3e9c1d(0, ())

class Type_resource_0_mjs_t2p_label_break_3901083___6f4fc4d8bc(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f6c6162656c5f627265616b5f33393031303833"
    __slots__ = ()
Type_resource_0_mjs_t2p_label_break_3901083___6f4fc4d8bc._empty_0 = Type_resource_0_mjs_t2p_label_break_3901083___6f4fc4d8bc(0, ())

class Type_resource_0_mjs_t2p_label_continue_390108_d58e8828ca(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f6c6162656c5f636f6e74696e75655f33393031303839"
    __slots__ = ()
Type_resource_0_mjs_t2p_label_continue_390108_d58e8828ca._empty_0 = Type_resource_0_mjs_t2p_label_continue_390108_d58e8828ca(0, ())

class Type_resource_0_mjs_t2p_switch_break_4001552__e071b850b5(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34303031353532"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4001552__e071b850b5._empty_0 = Type_resource_0_mjs_t2p_switch_break_4001552__e071b850b5(0, ())

class Type_resource_0_mjs_t2p_switch_break_4005648__01ba9df364(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34303035363438"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4005648__01ba9df364._empty_0 = Type_resource_0_mjs_t2p_switch_break_4005648__01ba9df364(0, ())

class Type_resource_0_mjs_t2p_switch_break_4247600__85efaa4752(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34323437363030"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4247600__85efaa4752._empty_0 = Type_resource_0_mjs_t2p_switch_break_4247600__85efaa4752(0, ())

class Type_resource_0_mjs_t2p_switch_break_4294397__545031577a(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34323934333937"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4294397__545031577a._empty_0 = Type_resource_0_mjs_t2p_switch_break_4294397__545031577a(0, ())

class Type_resource_0_mjs_t2p_switch_break_4413592__034e1c6596(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34343133353932"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4413592__034e1c6596._empty_0 = Type_resource_0_mjs_t2p_switch_break_4413592__034e1c6596(0, ())

class Type_resource_0_mjs_t2p_switch_break_4501968__3f013a548f(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34353031393638"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4501968__3f013a548f._empty_0 = Type_resource_0_mjs_t2p_switch_break_4501968__3f013a548f(0, ())

class Type_resource_0_mjs_t2p_switch_break_4518229__ea1a8c3782(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34353138323239"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4518229__ea1a8c3782._empty_0 = Type_resource_0_mjs_t2p_switch_break_4518229__ea1a8c3782(0, ())

class Type_resource_0_mjs_t2p_switch_break_4554837__93267710f0(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34353534383337"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4554837__93267710f0._empty_0 = Type_resource_0_mjs_t2p_switch_break_4554837__93267710f0(0, ())

class Type_resource_0_mjs_t2p_switch_break_4790263__c612d25419(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34373930323633"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4790263__c612d25419._empty_0 = Type_resource_0_mjs_t2p_switch_break_4790263__c612d25419(0, ())

class Type_resource_0_mjs_t2p_switch_break_4816592__5ed77bfeff(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34383136353932"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4816592__5ed77bfeff._empty_0 = Type_resource_0_mjs_t2p_switch_break_4816592__5ed77bfeff(0, ())

class Type_resource_0_mjs_t2p_switch_break_4816764__0e662fc56f(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34383136373634"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4816764__0e662fc56f._empty_0 = Type_resource_0_mjs_t2p_switch_break_4816764__0e662fc56f(0, ())

class Type_resource_0_mjs_t2p_switch_break_4134039__f3728f9902(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34313334303339"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4134039__f3728f9902._empty_0 = Type_resource_0_mjs_t2p_switch_break_4134039__f3728f9902(0, ())

class Type_resource_0_mjs_t2p_switch_break_4147455__c4a846f6ca(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34313437343535"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4147455__c4a846f6ca._empty_0 = Type_resource_0_mjs_t2p_switch_break_4147455__c4a846f6ca(0, ())

class Type_resource_0_mjs_t2p_switch_break_4162198__20998a61ae(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34313632313938"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4162198__20998a61ae._empty_0 = Type_resource_0_mjs_t2p_switch_break_4162198__20998a61ae(0, ())

class Type_resource_0_mjs_t2p_switch_break_4221849__aa6930ab52(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34323231383439"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4221849__aa6930ab52._empty_0 = Type_resource_0_mjs_t2p_switch_break_4221849__aa6930ab52(0, ())

class Type_resource_0_mjs_t2p_switch_break_4251049__4efa205c3b(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34323531303439"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4251049__4efa205c3b._empty_0 = Type_resource_0_mjs_t2p_switch_break_4251049__4efa205c3b(0, ())

class Type_resource_0_mjs_t2p_switch_break_4385568__fb8fd96b5e(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34333835353638"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4385568__fb8fd96b5e._empty_0 = Type_resource_0_mjs_t2p_switch_break_4385568__fb8fd96b5e(0, ())

class Type_resource_0_mjs_t2p_switch_break_4513837__904287a8f4(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34353133383337"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4513837__904287a8f4._empty_0 = Type_resource_0_mjs_t2p_switch_break_4513837__904287a8f4(0, ())

class Type_resource_0_mjs_t2p_switch_break_4546244__ffea4e1e96(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34353436323434"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4546244__ffea4e1e96._empty_0 = Type_resource_0_mjs_t2p_switch_break_4546244__ffea4e1e96(0, ())

class Type_resource_0_mjs_t2p_switch_break_4960394__fbcc90bbbf(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34393630333934"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4960394__fbcc90bbbf._empty_0 = Type_resource_0_mjs_t2p_switch_break_4960394__fbcc90bbbf(0, ())

class Type_resource_0_mjs_t2p_switch_break_4991403__ab676a8db1(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34393931343033"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4991403__ab676a8db1._empty_0 = Type_resource_0_mjs_t2p_switch_break_4991403__ab676a8db1(0, ())

class Type_resource_0_mjs_t2p_switch_break_5022887__f901edca8f(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35303232383837"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5022887__f901edca8f._empty_0 = Type_resource_0_mjs_t2p_switch_break_5022887__f901edca8f(0, ())

class Type_resource_0_mjs_t2p_switch_break_5180175__0a75414aa7(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35313830313735"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5180175__0a75414aa7._empty_0 = Type_resource_0_mjs_t2p_switch_break_5180175__0a75414aa7(0, ())

class Type_resource_0_mjs_t2p_switch_break_5180674__0b89166b12(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35313830363734"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5180674__0b89166b12._empty_0 = Type_resource_0_mjs_t2p_switch_break_5180674__0b89166b12(0, ())

class Type_resource_0_mjs_t2p_switch_break_5201075__df8a5e523c(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35323031303735"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5201075__df8a5e523c._empty_0 = Type_resource_0_mjs_t2p_switch_break_5201075__df8a5e523c(0, ())

class Type_resource_0_mjs_t2p_switch_break_5201885__32950bc3c6(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35323031383835"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5201885__32950bc3c6._empty_0 = Type_resource_0_mjs_t2p_switch_break_5201885__32950bc3c6(0, ())

class Type_resource_0_mjs_t2p_switch_break_5202250__14ad2b37af(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35323032323530"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5202250__14ad2b37af._empty_0 = Type_resource_0_mjs_t2p_switch_break_5202250__14ad2b37af(0, ())

class Type_resource_0_mjs_t2p_switch_break_5202843__e9e49f0fe0(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35323032383433"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5202843__e9e49f0fe0._empty_0 = Type_resource_0_mjs_t2p_switch_break_5202843__e9e49f0fe0(0, ())

class Type_resource_0_mjs_t2p_switch_break_5204201__a279d6e819(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35323034323031"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5204201__a279d6e819._empty_0 = Type_resource_0_mjs_t2p_switch_break_5204201__a279d6e819(0, ())

class Type_resource_0_mjs_t2p_switch_break_5235756__b726b2ed6a(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35323335373536"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5235756__b726b2ed6a._empty_0 = Type_resource_0_mjs_t2p_switch_break_5235756__b726b2ed6a(0, ())

class Type_resource_0_mjs_t2p_switch_break_5274673__9bbc759a96(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35323734363733"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5274673__9bbc759a96._empty_0 = Type_resource_0_mjs_t2p_switch_break_5274673__9bbc759a96(0, ())

class Type_resource_0_mjs_t2p_switch_break_5279631__7ddc399d49(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35323739363331"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5279631__7ddc399d49._empty_0 = Type_resource_0_mjs_t2p_switch_break_5279631__7ddc399d49(0, ())

class Type_resource_0_mjs_t2p_switch_break_5350588__462fdf9262(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35333530353838"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5350588__462fdf9262._empty_0 = Type_resource_0_mjs_t2p_switch_break_5350588__462fdf9262(0, ())

class Type_resource_0_mjs_t2p_switch_break_4904948__23d84a66d0(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34393034393438"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4904948__23d84a66d0._empty_0 = Type_resource_0_mjs_t2p_switch_break_4904948__23d84a66d0(0, ())

class Type_resource_0_mjs_t2p_switch_break_4980315__f2e2035d3d(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f34393830333135"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_4980315__f2e2035d3d._empty_0 = Type_resource_0_mjs_t2p_switch_break_4980315__f2e2035d3d(0, ())

class Type_resource_0_mjs_t2p_switch_break_5048903__34b6018f11(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35303438393033"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5048903__34b6018f11._empty_0 = Type_resource_0_mjs_t2p_switch_break_5048903__34b6018f11(0, ())

class Type_resource_0_mjs_t2p_switch_break_5160417__43fed61f6c(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35313630343137"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5160417__43fed61f6c._empty_0 = Type_resource_0_mjs_t2p_switch_break_5160417__43fed61f6c(0, ())

class Type_resource_0_mjs_t2p_switch_break_5295855__cf5f0c8526(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35323935383535"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5295855__cf5f0c8526._empty_0 = Type_resource_0_mjs_t2p_switch_break_5295855__cf5f0c8526(0, ())

class Type_resource_0_mjs_t2p_switch_break_5341995__b6e9002e8d(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35333431393935"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5341995__b6e9002e8d._empty_0 = Type_resource_0_mjs_t2p_switch_break_5341995__b6e9002e8d(0, ())

class Type_resource_0_mjs_t2p_label_break_5474894___3764d0d7a8(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f6c6162656c5f627265616b5f35343734383934"
    __slots__ = ()
Type_resource_0_mjs_t2p_label_break_5474894___3764d0d7a8._empty_0 = Type_resource_0_mjs_t2p_label_break_5474894___3764d0d7a8(0, ())

class Type_resource_0_mjs_t2p_label_continue_547490_ba449257a2(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f6c6162656c5f636f6e74696e75655f35343734393030"
    __slots__ = ()
Type_resource_0_mjs_t2p_label_continue_547490_ba449257a2._empty_0 = Type_resource_0_mjs_t2p_label_continue_547490_ba449257a2(0, ())

class Type_resource_0_mjs_t2p_label_break_5487364___cffb0282b0(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f6c6162656c5f627265616b5f35343837333634"
    __slots__ = ()
Type_resource_0_mjs_t2p_label_break_5487364___cffb0282b0._empty_0 = Type_resource_0_mjs_t2p_label_break_5487364___cffb0282b0(0, ())

class Type_resource_0_mjs_t2p_label_continue_548737_9861b055ec(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f6c6162656c5f636f6e74696e75655f35343837333730"
    __slots__ = ()
Type_resource_0_mjs_t2p_label_continue_548737_9861b055ec._empty_0 = Type_resource_0_mjs_t2p_label_continue_548737_9861b055ec(0, ())

class Type_resource_0_mjs_t2p_switch_break_5525178__f0de428ef8(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35353235313738"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5525178__f0de428ef8._empty_0 = Type_resource_0_mjs_t2p_switch_break_5525178__f0de428ef8(0, ())

class Type_resource_0_mjs_t2p_switch_break_5527155__04116b86b0(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35353237313535"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5527155__04116b86b0._empty_0 = Type_resource_0_mjs_t2p_switch_break_5527155__04116b86b0(0, ())

class Type_resource_0_mjs_t2p_switch_break_5564704__2d80bdfa9f(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35353634373034"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5564704__2d80bdfa9f._empty_0 = Type_resource_0_mjs_t2p_switch_break_5564704__2d80bdfa9f(0, ())

class Type_resource_0_mjs_t2p_switch_break_5625327__a811bae133(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35363235333237"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5625327__a811bae133._empty_0 = Type_resource_0_mjs_t2p_switch_break_5625327__a811bae133(0, ())

class Type_resource_0_mjs_t2p_switch_break_5633689__e36934b5c1(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35363333363839"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5633689__e36934b5c1._empty_0 = Type_resource_0_mjs_t2p_switch_break_5633689__e36934b5c1(0, ())

class Type_resource_0_mjs_t2p_switch_break_5519652__0fc9f4bd03(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f35353139363532"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_5519652__0fc9f4bd03._empty_0 = Type_resource_0_mjs_t2p_switch_break_5519652__0fc9f4bd03(0, ())
