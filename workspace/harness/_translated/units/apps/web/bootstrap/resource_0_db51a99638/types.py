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

class Type_resource_0_mjs_t2p_switch_break_138845___810627aaa1(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f313338383435"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_138845___810627aaa1._empty_0 = Type_resource_0_mjs_t2p_switch_break_138845___810627aaa1(0, ())

class Type_resource_0_mjs_t2p_switch_break_139622___be2c287883(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f313339363232"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_139622___be2c287883._empty_0 = Type_resource_0_mjs_t2p_switch_break_139622___be2c287883(0, ())

class Type_resource_0_mjs_t2p_switch_break_168344___6c84d93e82(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f313638333434"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_168344___6c84d93e82._empty_0 = Type_resource_0_mjs_t2p_switch_break_168344___6c84d93e82(0, ())

class Type_resource_0_mjs_t2p_switch_break_211076___479bd3e4a1(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f323131303736"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_211076___479bd3e4a1._empty_0 = Type_resource_0_mjs_t2p_switch_break_211076___479bd3e4a1(0, ())

class Type_resource_0_mjs_t2p_switch_break_124119___0cb5790677(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f313234313139"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_124119___0cb5790677._empty_0 = Type_resource_0_mjs_t2p_switch_break_124119___0cb5790677(0, ())

class Type_resource_0_mjs_t2p_switch_break_155208___1de0b7d428(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f313535323038"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_155208___1de0b7d428._empty_0 = Type_resource_0_mjs_t2p_switch_break_155208___1de0b7d428(0, ())

class Type_resource_0_mjs_t2p_switch_break_172235___4599fd45f0(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f313732323335"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_172235___4599fd45f0._empty_0 = Type_resource_0_mjs_t2p_switch_break_172235___4599fd45f0(0, ())

class Type_resource_0_mjs_t2p_switch_break_187217___a54f6edb5c(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f313837323137"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_187217___a54f6edb5c._empty_0 = Type_resource_0_mjs_t2p_switch_break_187217___a54f6edb5c(0, ())

class Type_resource_0_mjs_t2p_switch_break_207411___64046b5c01(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f323037343131"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_207411___64046b5c01._empty_0 = Type_resource_0_mjs_t2p_switch_break_207411___64046b5c01(0, ())

class Type_resource_0_mjs_t2p_switch_break_259594___ae41ef5e0c(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f323539353934"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_259594___ae41ef5e0c._empty_0 = Type_resource_0_mjs_t2p_switch_break_259594___ae41ef5e0c(0, ())

class Type_resource_0_mjs_t2p_switch_break_251001___13ccdb81e1(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f323531303031"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_251001___13ccdb81e1._empty_0 = Type_resource_0_mjs_t2p_switch_break_251001___13ccdb81e1(0, ())

class Type_resource_0_mjs_t2p_switch_break_287869___366d30f10d(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f323837383639"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_287869___366d30f10d._empty_0 = Type_resource_0_mjs_t2p_switch_break_287869___366d30f10d(0, ())

class Type_resource_0_mjs_t2p_switch_break_1582945__d4bf459265(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f31353832393435"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_1582945__d4bf459265._empty_0 = Type_resource_0_mjs_t2p_switch_break_1582945__d4bf459265(0, ())

class Type_resource_0_mjs_t2p_switch_break_1574352__d5ac502a4f(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f31353734333532"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_1574352__d5ac502a4f._empty_0 = Type_resource_0_mjs_t2p_switch_break_1574352__d5ac502a4f(0, ())

class Type_resource_0_mjs_t2p_switch_break_1694664__5c2a9dd7ef(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f31363934363634"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_1694664__5c2a9dd7ef._empty_0 = Type_resource_0_mjs_t2p_switch_break_1694664__5c2a9dd7ef(0, ())

class Type_resource_0_mjs_t2p_switch_break_1686071__87c5eeb577(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f31363836303731"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_1686071__87c5eeb577._empty_0 = Type_resource_0_mjs_t2p_switch_break_1686071__87c5eeb577(0, ())

class Type_resource_0_mjs_t2p_switch_break_1738962__fe3952d2ec(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f31373338393632"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_1738962__fe3952d2ec._empty_0 = Type_resource_0_mjs_t2p_switch_break_1738962__fe3952d2ec(0, ())

class Type_resource_0_mjs_t2p_switch_break_1731500__8ce04fffa8(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f31373331353030"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_1731500__8ce04fffa8._empty_0 = Type_resource_0_mjs_t2p_switch_break_1731500__8ce04fffa8(0, ())

class Type_resource_0_mjs_t2p_switch_break_1792955__d40bf145a0(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f31373932393535"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_1792955__d40bf145a0._empty_0 = Type_resource_0_mjs_t2p_switch_break_1792955__d40bf145a0(0, ())

class Type_resource_0_mjs_t2p_switch_break_2206412__556f916fc9(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32323036343132"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2206412__556f916fc9._empty_0 = Type_resource_0_mjs_t2p_switch_break_2206412__556f916fc9(0, ())

class Type_resource_0_mjs_t2p_switch_break_2267637__8b4ac0bc3d(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32323637363337"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2267637__8b4ac0bc3d._empty_0 = Type_resource_0_mjs_t2p_switch_break_2267637__8b4ac0bc3d(0, ())

class Type_resource_0_mjs_t2p_switch_break_2335924__b427efe3b8(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32333335393234"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2335924__b427efe3b8._empty_0 = Type_resource_0_mjs_t2p_switch_break_2335924__b427efe3b8(0, ())

class Type_resource_0_mjs_t2p_switch_break_2388300__2f152a5d22(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32333838333030"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2388300__2f152a5d22._empty_0 = Type_resource_0_mjs_t2p_switch_break_2388300__2f152a5d22(0, ())

class Type_resource_0_mjs_t2p_switch_break_2391716__7b32ba3fe9(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32333931373136"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2391716__7b32ba3fe9._empty_0 = Type_resource_0_mjs_t2p_switch_break_2391716__7b32ba3fe9(0, ())

class Type_resource_0_mjs_t2p_switch_break_2415249__3fc2f1fafd(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32343135323439"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2415249__3fc2f1fafd._empty_0 = Type_resource_0_mjs_t2p_switch_break_2415249__3fc2f1fafd(0, ())

class Type_resource_0_mjs_t2p_switch_break_2424411__ebf05b946f(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32343234343131"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2424411__ebf05b946f._empty_0 = Type_resource_0_mjs_t2p_switch_break_2424411__ebf05b946f(0, ())

class Type_resource_0_mjs_t2p_switch_break_2429434__7dca228a39(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32343239343334"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2429434__7dca228a39._empty_0 = Type_resource_0_mjs_t2p_switch_break_2429434__7dca228a39(0, ())

class Type_resource_0_mjs_t2p_switch_break_2496234__e409cc4a18(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32343936323334"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2496234__e409cc4a18._empty_0 = Type_resource_0_mjs_t2p_switch_break_2496234__e409cc4a18(0, ())

class Type_resource_0_mjs_t2p_switch_break_2550475__3c5b9fe7e3(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32353530343735"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2550475__3c5b9fe7e3._empty_0 = Type_resource_0_mjs_t2p_switch_break_2550475__3c5b9fe7e3(0, ())

class Type_resource_0_mjs_t2p_switch_break_2555396__10724e19f0(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32353535333936"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2555396__10724e19f0._empty_0 = Type_resource_0_mjs_t2p_switch_break_2555396__10724e19f0(0, ())

class Type_resource_0_mjs_t2p_switch_break_2583138__4cb686f5ac(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32353833313338"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2583138__4cb686f5ac._empty_0 = Type_resource_0_mjs_t2p_switch_break_2583138__4cb686f5ac(0, ())

class Type_resource_0_mjs_t2p_switch_break_2587961__75dde7c39d(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32353837393631"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2587961__75dde7c39d._empty_0 = Type_resource_0_mjs_t2p_switch_break_2587961__75dde7c39d(0, ())

class Type_resource_0_mjs_t2p_switch_break_2596180__c827213094(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32353936313830"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2596180__c827213094._empty_0 = Type_resource_0_mjs_t2p_switch_break_2596180__c827213094(0, ())

class Type_resource_0_mjs_t2p_switch_break_2598266__e82a540493(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32353938323636"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2598266__e82a540493._empty_0 = Type_resource_0_mjs_t2p_switch_break_2598266__e82a540493(0, ())

class Type_resource_0_mjs_t2p_switch_break_2726947__072342bc86(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32373236393437"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2726947__072342bc86._empty_0 = Type_resource_0_mjs_t2p_switch_break_2726947__072342bc86(0, ())

class Type_resource_0_mjs_t2p_switch_break_2730492__8cbac7b45c(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32373330343932"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2730492__8cbac7b45c._empty_0 = Type_resource_0_mjs_t2p_switch_break_2730492__8cbac7b45c(0, ())

class Type_resource_0_mjs_t2p_switch_break_2821705__475cf40f98(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32383231373035"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2821705__475cf40f98._empty_0 = Type_resource_0_mjs_t2p_switch_break_2821705__475cf40f98(0, ())

class Type_resource_0_mjs_t2p_switch_break_2823412__71f213260d(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32383233343132"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2823412__71f213260d._empty_0 = Type_resource_0_mjs_t2p_switch_break_2823412__71f213260d(0, ())

class Type_resource_0_mjs_t2p_switch_break_2830190__7f35d6d36e(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32383330313930"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2830190__7f35d6d36e._empty_0 = Type_resource_0_mjs_t2p_switch_break_2830190__7f35d6d36e(0, ())

class Type_resource_0_mjs_t2p_switch_break_2840392__1aa13108fb(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32383430333932"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2840392__1aa13108fb._empty_0 = Type_resource_0_mjs_t2p_switch_break_2840392__1aa13108fb(0, ())

class Type_resource_0_mjs_t2p_switch_break_2896030__c12d481b2c(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32383936303330"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2896030__c12d481b2c._empty_0 = Type_resource_0_mjs_t2p_switch_break_2896030__c12d481b2c(0, ())

class Type_resource_0_mjs_t2p_switch_break_3083747__02a7df3d6e(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33303833373437"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3083747__02a7df3d6e._empty_0 = Type_resource_0_mjs_t2p_switch_break_3083747__02a7df3d6e(0, ())

class Type_resource_0_mjs_t2p_switch_break_3273115__af0a81fee1(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33323733313135"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3273115__af0a81fee1._empty_0 = Type_resource_0_mjs_t2p_switch_break_3273115__af0a81fee1(0, ())

class Type_resource_0_mjs_t2p_switch_break_3275663__4cc2d69500(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33323735363633"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3275663__4cc2d69500._empty_0 = Type_resource_0_mjs_t2p_switch_break_3275663__4cc2d69500(0, ())

class Type_resource_0_mjs_t2p_switch_break_3299065__e3f6af9071(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33323939303635"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3299065__e3f6af9071._empty_0 = Type_resource_0_mjs_t2p_switch_break_3299065__e3f6af9071(0, ())

class Type_resource_0_mjs_t2p_switch_break_3300517__da9d7872a5(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33333030353137"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3300517__da9d7872a5._empty_0 = Type_resource_0_mjs_t2p_switch_break_3300517__da9d7872a5(0, ())

class Type_resource_0_mjs_t2p_switch_break_3300857__c7c1b9c861(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33333030383537"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3300857__c7c1b9c861._empty_0 = Type_resource_0_mjs_t2p_switch_break_3300857__c7c1b9c861(0, ())

class Type_resource_0_mjs_t2p_switch_break_3302061__7aa4adac30(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33333032303631"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3302061__7aa4adac30._empty_0 = Type_resource_0_mjs_t2p_switch_break_3302061__7aa4adac30(0, ())

class Type_resource_0_mjs_t2p_switch_break_2034890__e43733d331(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32303334383930"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2034890__e43733d331._empty_0 = Type_resource_0_mjs_t2p_switch_break_2034890__e43733d331(0, ())

class Type_resource_0_mjs_t2p_switch_break_2411088__93000a6a37(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32343131303838"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2411088__93000a6a37._empty_0 = Type_resource_0_mjs_t2p_switch_break_2411088__93000a6a37(0, ())

class Type_resource_0_mjs_t2p_switch_break_2441767__649b110cae(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32343431373637"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2441767__649b110cae._empty_0 = Type_resource_0_mjs_t2p_switch_break_2441767__649b110cae(0, ())

class Type_resource_0_mjs_t2p_switch_break_2449549__71a166cfb4(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32343439353439"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2449549__71a166cfb4._empty_0 = Type_resource_0_mjs_t2p_switch_break_2449549__71a166cfb4(0, ())

class Type_resource_0_mjs_t2p_switch_break_2904834__d33fb2fcd0(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32393034383334"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2904834__d33fb2fcd0._empty_0 = Type_resource_0_mjs_t2p_switch_break_2904834__d33fb2fcd0(0, ())

class Type_resource_0_mjs_t2p_switch_break_2905276__a2fda70702(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32393035323736"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2905276__a2fda70702._empty_0 = Type_resource_0_mjs_t2p_switch_break_2905276__a2fda70702(0, ())

class Type_resource_0_mjs_t2p_switch_break_2921673__b558deb72e(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f32393231363733"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_2921673__b558deb72e._empty_0 = Type_resource_0_mjs_t2p_switch_break_2921673__b558deb72e(0, ())

class Type_resource_0_mjs_t2p_switch_break_3043322__5acc6973da(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33303433333232"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3043322__5acc6973da._empty_0 = Type_resource_0_mjs_t2p_switch_break_3043322__5acc6973da(0, ())

class Type_resource_0_mjs_t2p_switch_break_3062570__ae13f012fc(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33303632353730"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3062570__ae13f012fc._empty_0 = Type_resource_0_mjs_t2p_switch_break_3062570__ae13f012fc(0, ())

class Type_resource_0_mjs_t2p_switch_break_3115612__9ff89a01b9(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33313135363132"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3115612__9ff89a01b9._empty_0 = Type_resource_0_mjs_t2p_switch_break_3115612__9ff89a01b9(0, ())

class Type_resource_0_mjs_t2p_switch_break_3144052__32cd7ac609(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33313434303532"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3144052__32cd7ac609._empty_0 = Type_resource_0_mjs_t2p_switch_break_3144052__32cd7ac609(0, ())

class Type_resource_0_mjs_t2p_switch_break_3145035__e0a927a473(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33313435303335"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3145035__e0a927a473._empty_0 = Type_resource_0_mjs_t2p_switch_break_3145035__e0a927a473(0, ())

class Type_resource_0_mjs_t2p_switch_break_3151431__848c213996(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33313531343331"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3151431__848c213996._empty_0 = Type_resource_0_mjs_t2p_switch_break_3151431__848c213996(0, ())

class Type_resource_0_mjs_t2p_switch_break_3154364__d2fe46b715(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33313534333634"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3154364__d2fe46b715._empty_0 = Type_resource_0_mjs_t2p_switch_break_3154364__d2fe46b715(0, ())

class Type_resource_0_mjs_t2p_switch_break_3158664__ab4d6927c5(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33313538363634"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3158664__ab4d6927c5._empty_0 = Type_resource_0_mjs_t2p_switch_break_3158664__ab4d6927c5(0, ())

class Type_resource_0_mjs_t2p_switch_break_3166986__46c257ea6d(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33313636393836"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3166986__46c257ea6d._empty_0 = Type_resource_0_mjs_t2p_switch_break_3166986__46c257ea6d(0, ())

class Type_resource_0_mjs_t2p_switch_break_3235922__2d1a240393(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33323335393232"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3235922__2d1a240393._empty_0 = Type_resource_0_mjs_t2p_switch_break_3235922__2d1a240393(0, ())

class Type_resource_0_mjs_t2p_switch_break_3481235__d389696fa5(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33343831323335"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3481235__d389696fa5._empty_0 = Type_resource_0_mjs_t2p_switch_break_3481235__d389696fa5(0, ())

class Type_resource_0_mjs_t2p_switch_break_3522977__8069e576bc(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33353232393737"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3522977__8069e576bc._empty_0 = Type_resource_0_mjs_t2p_switch_break_3522977__8069e576bc(0, ())

class Type_resource_0_mjs_t2p_switch_break_3561868__15fc5bc936(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33353631383638"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3561868__15fc5bc936._empty_0 = Type_resource_0_mjs_t2p_switch_break_3561868__15fc5bc936(0, ())

class Type_resource_0_mjs_t2p_switch_break_3553275__3e4fc65d07(_FlatEnum):
    "Source enumeration: t2p_u7265736f757263655f305f6d6a73_s7432705f7377697463685f627265616b5f33353533323735"
    __slots__ = ()
Type_resource_0_mjs_t2p_switch_break_3553275__3e4fc65d07._empty_0 = Type_resource_0_mjs_t2p_switch_break_3553275__3e4fc65d07(0, ())
