# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_aaeed721e2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aaeed721e2(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aaeed721e2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aaeed721e2, unit_0fd696333616, unit_2ebef5f2b51b, unit_3f4e06fa61c5, unit_73e301235121, unit_84a3b08d1640, unit_9418e6777684, unit_978244ecfe9e, unit_ac2a4879f67a, unit_b831b87eabba, unit_bfa99d506545, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aaeed721e2:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_7 as unit_2ebef5f2b51b
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_8 as unit_3f4e06fa61c5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_6 as unit_84a3b08d1640
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_c as unit_9418e6777684
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_b as unit_b831b87eabba
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_d as unit_bfa99d506545
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aaeed721e2 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9bb73cf830
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[cC][0-9a-z]{6,}$/", True)
        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_2, True)
        value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_7403b64ebb
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[0-9a-z]+$/", True)
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_4, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_e19907607d
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[0-7][0-9A-HJKMNP-TV-Za-hjkmnp-tv-z]{25}$/", True)
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_8, True)
        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_6990b5af50
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[0-9a-vA-V]{20}$/", True)
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_11, True)
        value_13 = state.global____npm_cache_packages_e149b34141797f1bdf_0e7734d7ff
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[A-Za-z0-9]{27}$/", True)
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_14, True)
        value_16 = state.global____npm_cache_packages_e149b34141797f1bdf_b3c54b583d
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[a-zA-Z0-9_-]{21}$/", True)
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_17, True)
        value_19 = state.global____npm_cache_packages_e149b34141797f1bdf_c5cc63e677
        value_19 = value_19._value if not value_19._state else value_19.get()
        value_20 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^P(?:(\\d+W)|(?!.*W)(?=\\d|T\\d)(\\d+Y)?(\\d+M)?(\\d+D)?(T(?=\\d)(\\d+H)?(\\d+M)?(\\d+([.,]\\d+)?S)?)?)$/", True)
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_20, True)
        value_22 = state.global____npm_cache_packages_e149b34141797f1bdf_c6fcf2d5a4
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[-+]?P(?!$)(?:(?:[-+]?\\d+Y)|(?:[-+]?\\d+[.,]\\d+Y$))?(?:(?:[-+]?\\d+M)|(?:[-+]?\\d+[.,]\\d+M$))?(?:(?:[-+]?\\d+W)|(?:[-+]?\\d+[.,]\\d+W$))?(?:(?:[-+]?\\d+D)|(?:[-+]?\\d+[.,]\\d+D$))?(?:T(?=[\\d+-])(?:(?:[-+]?\\d+H)|(?:[-+]?\\d+[.,]\\d+H$))?(?:(?:[-+]?\\d+M)|(?:[-+]?\\d+[.,]\\d+M$))?(?:[-+]?\\d+(?:[.,]\\d+)?S)?)??$/", True)
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_23, True)
        value_25 = state.global____npm_cache_packages_e149b34141797f1bdf_e75c696ace
        value_25 = value_25._value if not value_25._state else value_25.get()
        value_26 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})$/", True)
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_26, True)
        value_28 = state.global____npm_cache_packages_e149b34141797f1bdf_007ffbd929
        value_28 = value_28._value if not value_28._state else value_28.get()
        def value_29():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_815b8a539b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_29()
            return _Function(unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_815b8a539b, invoke, clone, state._function_code(unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_815b8a539b), (state, ))
        value_30 = value_29()
        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "uuid", 1.0, "(version) => {\n    if (!version)\n        return /^([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-8][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}|00000000-0000-0000-0000-000000000000|ffffffff-ffff-ffff-ffff-ffffffffffff)$/;\n    return new RegExp(`^([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-${version}[0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12})$`);\n}", False, True, value_30, True)
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_31, True)
        value_33 = state.global____npm_cache_packages_e149b34141797f1bdf_cb7ffd156d
        value_33 = value_33._value if not value_33._state else value_33.get()
        value_34 = state.global____npm_cache_packages_e149b34141797f1bdf_007ffbd929
        value_34 = value_34._value if not value_34._state else value_34.get()
        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_34, "uuid", True)
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_37 = 4.0
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_37,))
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_39], 1)
        local_t2p_l59_1390630493_40 = _Cell(value_40)
        value_42 = local_t2p_l59_1390630493_40
        value_43 = value_42
        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_35, value_36, value_43, "uuid", True, True)
        value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_44, True)
        value_46 = state.global____npm_cache_packages_e149b34141797f1bdf_1ee61f8119
        value_46 = value_46._value if not value_46._state else value_46.get()
        value_47 = state.global____npm_cache_packages_e149b34141797f1bdf_007ffbd929
        value_47 = value_47._value if not value_47._state else value_47.get()
        value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_47, "uuid", True)
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_50 = 6.0
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_50,))
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l60_9f8a8b22eb_53 = _Cell(value_53)
        value_55 = local_t2p_l60_9f8a8b22eb_53
        value_56 = value_55
        value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_48, value_49, value_56, "uuid", True, True)
        value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_46, value_57, True)
        value_59 = state.global____npm_cache_packages_e149b34141797f1bdf_3cc37c5725
        value_59 = value_59._value if not value_59._state else value_59.get()
        value_60 = state.global____npm_cache_packages_e149b34141797f1bdf_007ffbd929
        value_60 = value_60._value if not value_60._state else value_60.get()
        value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_60, "uuid", True)
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_63 = 7.0
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_63,))
        value_65 = _Cell(value_64)
        value_66 = _Vector([value_65], 1)
        local_t2p_l61_2f58a2b6a6_66 = _Cell(value_66)
        value_68 = local_t2p_l61_2f58a2b6a6_66
        value_69 = value_68
        value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_61, value_62, value_69, "uuid", True, True)
        value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_59, value_70, True)
        value_72 = state.global____npm_cache_packages_e149b34141797f1bdf_3f898a51bb
        value_72 = value_72._value if not value_72._state else value_72.get()
        value_73 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^(?:[A-Za-z0-9_'+\\-]+\\.)*[A-Za-z0-9_'+\\-]*[A-Za-z0-9_+-]@(?:[A-Za-z0-9][A-Za-z0-9\\-]*\\.)+[A-Za-z]{2,}$/", True)
        value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_72, value_73, True)
        value_75 = state.global____npm_cache_packages_e149b34141797f1bdf_76f3c3ab7c
        value_75 = value_75._value if not value_75._state else value_75.get()
        value_76 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$/", True)
        value_77 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_75, value_76, True)
        value_78 = state.global____npm_cache_packages_e149b34141797f1bdf_b914cf68f7
        value_78 = value_78._value if not value_78._state else value_78.get()
        value_79 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^(([^<>()\\[\\]\\\\.,;:\\s@\"]+(\\.[^<>()\\[\\]\\\\.,;:\\s@\"]+)*)|(\".+\"))@((\\[[0-9]{1,3}\\.[0-9]{1,3}\\.[0-9]{1,3}\\.[0-9]{1,3}])|(([a-zA-Z\\-0-9]+\\.)+[a-zA-Z]{2,}))$/", True)
        value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_78, value_79, True)
        value_81 = state.global____npm_cache_packages_e149b34141797f1bdf_a57056f289
        value_81 = value_81._value if not value_81._state else value_81.get()
        value_82 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[^\\s@\"]{1,64}@[^\\s@]{1,255}$/u", True)
        value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_81, value_82, True)
        value_84 = state.global____npm_cache_packages_e149b34141797f1bdf_20d56307a7
        value_84 = value_84._value if not value_84._state else value_84.get()
        value_85 = state.global____npm_cache_packages_e149b34141797f1bdf_a57056f289
        value_85 = value_85._value if not value_85._state else value_85.get()
        value_86 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_85, "unicodeEmail", True)
        value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_84, value_86, True)
        value_88 = state.global____npm_cache_packages_e149b34141797f1bdf_7271f33d7a
        value_88 = value_88._value if not value_88._state else value_88.get()
        value_89 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$/", True)
        value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_88, value_89, True)
        value_91 = state.global____npm_cache_packages_e149b34141797f1bdf_07535703ec
        value_91 = value_91._value if not value_91._state else value_91.get()
        value_92 = "^(?=[\\s\\S]*[\\p{Extended_Pictographic}\\p{Regional_Indicator}\\u20E3])[\\p{Extended_Pictographic}\\p{Emoji_Component}]+$"
        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
        value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_91, value_93, True)
        value_95 = state.global____npm_cache_packages_e149b34141797f1bdf_1f42664699
        value_95 = value_95._value if not value_95._state else value_95.get()
        value_96 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^(?:(?:25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])\\.){3}(?:25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])$/", True)
        value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_95, value_96, True)
        value_98 = state.global____npm_cache_packages_e149b34141797f1bdf_bdb18c8dc2
        value_98 = value_98._value if not value_98._state else value_98.get()
        value_99 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^(([0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}|([0-9a-fA-F]{1,4}:){1,7}:|([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}|([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2}|([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3}|([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4}|([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5}|[0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6})|:((:[0-9a-fA-F]{1,4}){1,7}|:))$/", True)
        value_100 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_98, value_99, True)
        value_101 = state.global____npm_cache_packages_e149b34141797f1bdf_bf2aad49b3
        value_101 = value_101._value if not value_101._state else value_101.get()
        def value_102():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_bfa99d506545.fn____npm_cache_packages_e149b34141797f1bdf_553dc35d59(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_102()
            return _Function(unit_bfa99d506545.fn____npm_cache_packages_e149b34141797f1bdf_553dc35d59, invoke, clone, state._function_code(unit_bfa99d506545.fn____npm_cache_packages_e149b34141797f1bdf_553dc35d59), (state, ))
        value_103 = value_102()
        value_104 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "mac", 1.0, "(delimiter) => {\n    const escapedDelim = util.escapeRegex(delimiter ?? \":\");\n    return new RegExp(`^(?:[0-9A-F]{2}${escapedDelim}){5}[0-9A-F]{2}$|^(?:[0-9a-f]{2}${escapedDelim}){5}[0-9a-f]{2}$`);\n}", False, True, value_103, True)
        value_105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_101, value_104, True)
        value_106 = state.global____npm_cache_packages_e149b34141797f1bdf_da15a61342
        value_106 = value_106._value if not value_106._state else value_106.get()
        value_107 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^((25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])\\.){3}(25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])\\/([0-9]|[1-2][0-9]|3[0-2])$/", True)
        value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_106, value_107, True)
        value_109 = state.global____npm_cache_packages_e149b34141797f1bdf_501caa2d29
        value_109 = value_109._value if not value_109._state else value_109.get()
        value_110 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^(([0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}|([0-9a-fA-F]{1,4}:){1,7}:|([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}|([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2}|([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3}|([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4}|([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5}|[0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6})|:((:[0-9a-fA-F]{1,4}){1,7}|:))\\/(12[0-8]|1[01][0-9]|[1-9]?[0-9])$/", True)
        value_111 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_109, value_110, True)
        value_112 = state.global____npm_cache_packages_e149b34141797f1bdf_f9f14ba0e4
        value_112 = value_112._value if not value_112._state else value_112.get()
        value_113 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^$|^(?:[0-9a-zA-Z+/]{4})*(?:(?:[0-9a-zA-Z+/]{2}==)|(?:[0-9a-zA-Z+/]{3}=))?$/", True)
        value_114 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_112, value_113, True)
        value_115 = state.global____npm_cache_packages_e149b34141797f1bdf_269b9a3516
        value_115 = value_115._value if not value_115._state else value_115.get()
        value_116 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^(?:[A-Za-z0-9_-]{4})*(?:[A-Za-z0-9_-]{2,3})?$/", True)
        value_117 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_115, value_116, True)
        value_118 = state.global____npm_cache_packages_e149b34141797f1bdf_838168de86
        value_118 = value_118._value if not value_118._state else value_118.get()
        value_119 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^(?=.{1,253}\\.?$)[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\\.[a-zA-Z0-9](?:[-0-9a-zA-Z]{0,61}[0-9a-zA-Z])?)*\\.?$/", True)
        value_120 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_118, value_119, True)
        value_121 = state.global____npm_cache_packages_e149b34141797f1bdf_7eefe2ad5c
        value_121 = value_121._value if not value_121._state else value_121.get()
        value_122 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^(?=.{1,253}$)([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\\.)+[a-zA-Z]{2,63}$/", True)
        value_123 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_121, value_122, True)
        value_124 = state.global____npm_cache_packages_e149b34141797f1bdf_bc813496c6
        value_124 = value_124._value if not value_124._state else value_124.get()
        value_125 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^https?$/", True)
        value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_124, value_125, True)
        value_127 = state.global____npm_cache_packages_e149b34141797f1bdf_2b6f4885aa
        value_127 = value_127._value if not value_127._state else value_127.get()
        value_128 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^\\+[1-9]\\d{6,14}$/", True)
        value_129 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_127, value_128, True)
        value_130 = state.global____npm_cache_packages_e149b34141797f1bdf_7244fae0a1
        value_130 = value_130._value if not value_130._state else value_130.get()
        value_131 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^\\d(?:[ -]?\\d){11,18}$/", True)
        value_132 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_130, value_131, True)
        value_133 = state.global____npm_cache_packages_e149b34141797f1bdf_fdae4d7c8f
        value_133 = value_133._value if not value_133._state else value_133.get()
        value_134 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^(?:AED|AFN|ALL|AMD|AOA|ARS|AUD|AWG|AZN|BAM|BBD|BDT|BHD|BIF|BMD|BND|BOB|BOV|BRL|BSD|BTN|BWP|BYN|BZD|CAD|CDF|CHE|CHF|CHW|CLF|CLP|CNY|COP|COU|CRC|CUP|CVE|CZK|DJF|DKK|DOP|DZD|EGP|ERN|ETB|EUR|FJD|FKP|GBP|GEL|GHS|GIP|GMD|GNF|GTQ|GYD|HKD|HNL|HTG|HUF|IDR|ILS|INR|IQD|IRR|ISK|JMD|JOD|JPY|KES|KGS|KHR|KMF|KPW|KRW|KWD|KYD|KZT|LAK|LBP|LKR|LRD|LSL|LYD|MAD|MDL|MGA|MKD|MMK|MNT|MOP|MRU|MUR|MVR|MWK|MXN|MXV|MYR|MZN|NAD|NGN|NIO|NOK|NPR|NZD|OMR|PAB|PEN|PGK|PHP|PKR|PLN|PYG|QAR|RON|RSD|RUB|RWF|SAR|SBD|SCR|SDG|SEK|SGD|SHP|SLE|SOS|SRD|SSP|STN|SVC|SYP|SZL|THB|TJS|TMT|TND|TOP|TRY|TTD|TWD|TZS|UAH|UGX|USD|USN|UYI|UYU|UYW|UZS|VED|VES|VND|VUV|WST|XAD|XAF|XAG|XAU|XBA|XBB|XBC|XBD|XCD|XCG|XDR|XOF|XPD|XPF|XPT|XSU|XTS|XUA|XXX|YER|ZAR|ZMW|ZWG)$/", True)
        value_135 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_133, value_134, True)
        value_136 = state.global____npm_cache_packages_e149b34141797f1bdf_52a3fd4cf7
        value_136 = value_136._value if not value_136._state else value_136.get()
        value_137 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[A-Z]{2}(?!00|01|99)\\d{2}[A-Z0-9]{11,30}$/", True)
        value_138 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_136, value_137, True)
        value_139 = state.global____npm_cache_packages_e149b34141797f1bdf_24160ac99d
        value_139 = value_139._value if not value_139._state else value_139.get()
        value_140 = "(?:(?:\\d\\d[2468][048]|\\d\\d[13579][26]|\\d\\d0[48]|[02468][048]00|[13579][26]00)-02-29|\\d{4}-(?:(?:0[13578]|1[02])-(?:0[1-9]|[12]\\d|3[01])|(?:0[469]|11)-(?:0[1-9]|[12]\\d|30)|(?:02)-(?:0[1-9]|1\\d|2[0-8])))"
        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
        value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_139, value_141, True)
        value_143 = state.global____npm_cache_packages_e149b34141797f1bdf_a4e1996cbf
        value_143 = value_143._value if not value_143._state else value_143.get()
        def value_144():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_82fec1d0a7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_144()
            return _Function(unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_82fec1d0a7, invoke, clone, state._function_code(unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_82fec1d0a7), (state, ))
        value_145 = value_144()
        value_146 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:8081", "anchor", 1.0, "function anchor(source) {\n    return new RegExp(`^${source}$`);\n}", True, True, value_145, True)
        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_148 = state.global____npm_cache_packages_e149b34141797f1bdf_24160ac99d
        value_148 = value_148._value if not value_148._state else value_148.get()
        value_149 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_148, "dateSource", True)
        value_150 = _Cell(value_149)
        value_151 = _Vector([value_150], 1)
        local_t2p_l62_b3013a9588_151 = _Cell(value_151)
        value_153 = local_t2p_l62_b3013a9588_151
        value_154 = value_153
        value_155 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_146, value_147, value_154, "anchor", True, True)
        value_156 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_143, value_155, True)
        value_157 = state.global____npm_cache_packages_e149b34141797f1bdf_42216d2507
        value_157 = value_157._value if not value_157._state else value_157.get()
        value_158 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[\\s\\S]{0,}$/", True)
        value_159 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_157, value_158, True)
        value_160 = state.global____npm_cache_packages_e149b34141797f1bdf_34f33eb323
        value_160 = value_160._value if not value_160._state else value_160.get()
        def value_161():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b831b87eabba.fn____npm_cache_packages_e149b34141797f1bdf_8c0596cb05(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_161()
            return _Function(unit_b831b87eabba.fn____npm_cache_packages_e149b34141797f1bdf_8c0596cb05, invoke, clone, state._function_code(unit_b831b87eabba.fn____npm_cache_packages_e149b34141797f1bdf_8c0596cb05), (state, ))
        value_162 = value_161()
        value_163 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "string", 1.0, "(params) => {\n    const regex = params ? `[\\\\s\\\\S]{${params?.minimum ?? 0},${params?.maximum ?? \"\"}}` : `[\\\\s\\\\S]*`;\n    return new RegExp(`^${regex}$`);\n}", False, True, value_162, True)
        value_164 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_160, value_163, True)
        value_165 = state.global____npm_cache_packages_e149b34141797f1bdf_7bae42a2c2
        value_165 = value_165._value if not value_165._state else value_165.get()
        value_166 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^-?\\d+n?$/", True)
        value_167 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_165, value_166, True)
        value_168 = state.global____npm_cache_packages_e149b34141797f1bdf_02f674a6ac
        value_168 = value_168._value if not value_168._state else value_168.get()
        value_169 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^-?\\d+$/", True)
        value_170 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_168, value_169, True)
        value_171 = state.global____npm_cache_packages_e149b34141797f1bdf_8b70c589cd
        value_171 = value_171._value if not value_171._state else value_171.get()
        value_172 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^-?\\d+(?:\\.\\d+)?$/", True)
        value_173 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_171, value_172, True)
        value_174 = state.global____npm_cache_packages_e149b34141797f1bdf_16fed304f5
        value_174 = value_174._value if not value_174._state else value_174.get()
        value_175 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^(?:true|false)$/i", True)
        value_176 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_174, value_175, True)
        value_177 = state.global____npm_cache_packages_e149b34141797f1bdf_6899f0039f
        value_177 = value_177._value if not value_177._state else value_177.get()
        value_178 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^null$/i", True)
        value_179 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_177, value_178, True)
        value_180 = state.global____npm_cache_packages_e149b34141797f1bdf_c5ffcd2bcb
        value_180 = value_180._value if not value_180._state else value_180.get()
        value_181 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^undefined$/i", True)
        value_182 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_180, value_181, True)
        value_183 = state.global____npm_cache_packages_e149b34141797f1bdf_d6ca96930e
        value_183 = value_183._value if not value_183._state else value_183.get()
        value_184 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[^A-Z]*$/", True)
        value_185 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_183, value_184, True)
        value_186 = state.global____npm_cache_packages_e149b34141797f1bdf_a3468c81be
        value_186 = value_186._value if not value_186._state else value_186.get()
        value_187 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[^a-z]*$/", True)
        value_188 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_186, value_187, True)
        value_189 = state.global____npm_cache_packages_e149b34141797f1bdf_2c6f004111
        value_189 = value_189._value if not value_189._state else value_189.get()
        value_190 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[0-9a-fA-F]*$/", True)
        value_191 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_189, value_190, True)
        value_192 = state.global____npm_cache_packages_e149b34141797f1bdf_58ce58ffe8
        value_192 = value_192._value if not value_192._state else value_192.get()
        value_193 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[0-9a-fA-F]{32}$/", True)
        value_194 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_192, value_193, True)
        value_195 = state.global____npm_cache_packages_e149b34141797f1bdf_f956e1233c
        value_195 = value_195._value if not value_195._state else value_195.get()
        def value_196():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_196()
            return _Function(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c, invoke, clone, state._function_code(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c), (state, ))
        value_197 = value_196()
        value_198 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:10388", "fixedBase64", 2.0, "function fixedBase64(bodyLength, padding) {\n    return new RegExp(`^[A-Za-z0-9+/]{${bodyLength}}${padding}$`);\n}", True, True, value_197, True)
        value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_200 = 22.0
        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_200,))
        value_202 = _Cell(value_201)
        value_203 = "=="
        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_203,))
        value_205 = _Cell(value_204)
        value_206 = _Vector([value_202, value_205], 2)
        local_t2p_l63_db453540ac_206 = _Cell(value_206)
        value_208 = local_t2p_l63_db453540ac_206
        value_209 = value_208
        value_210 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_198, value_199, value_209, "fixedBase64", True, True)
        value_211 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_195, value_210, True)
        value_212 = state.global____npm_cache_packages_e149b34141797f1bdf_57029946c7
        value_212 = value_212._value if not value_212._state else value_212.get()
        def value_213():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_213()
            return _Function(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2, invoke, clone, state._function_code(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2), (state, ))
        value_214 = value_213()
        value_215 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:10577", "fixedBase64url", 1.0, "function fixedBase64url(length) {\n    return new RegExp(`^[A-Za-z0-9_-]{${length}}$`);\n}", True, True, value_214, True)
        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_217 = 22.0
        value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_217,))
        value_219 = _Cell(value_218)
        value_220 = _Vector([value_219], 1)
        local_t2p_l64_adcd6ff785_220 = _Cell(value_220)
        value_222 = local_t2p_l64_adcd6ff785_220
        value_223 = value_222
        value_224 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_215, value_216, value_223, "fixedBase64url", True, True)
        value_225 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_212, value_224, True)
        value_226 = state.global____npm_cache_packages_e149b34141797f1bdf_2e41fedc91
        value_226 = value_226._value if not value_226._state else value_226.get()
        value_227 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[0-9a-fA-F]{40}$/", True)
        value_228 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_226, value_227, True)
        value_229 = state.global____npm_cache_packages_e149b34141797f1bdf_c9d875eeee
        value_229 = value_229._value if not value_229._state else value_229.get()
        def value_230():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_230()
            return _Function(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c, invoke, clone, state._function_code(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c), (state, ))
        value_231 = value_230()
        value_232 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:10388", "fixedBase64", 2.0, "function fixedBase64(bodyLength, padding) {\n    return new RegExp(`^[A-Za-z0-9+/]{${bodyLength}}${padding}$`);\n}", True, True, value_231, True)
        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_234 = 27.0
        value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_234,))
        value_236 = _Cell(value_235)
        value_237 = "="
        value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_237,))
        value_239 = _Cell(value_238)
        value_240 = _Vector([value_236, value_239], 2)
        local_t2p_l65_f9c133897b_240 = _Cell(value_240)
        value_242 = local_t2p_l65_f9c133897b_240
        value_243 = value_242
        value_244 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_232, value_233, value_243, "fixedBase64", True, True)
        value_245 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_229, value_244, True)
        value_246 = state.global____npm_cache_packages_e149b34141797f1bdf_259c27839a
        value_246 = value_246._value if not value_246._state else value_246.get()
        def value_247():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_247()
            return _Function(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2, invoke, clone, state._function_code(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2), (state, ))
        value_248 = value_247()
        value_249 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:10577", "fixedBase64url", 1.0, "function fixedBase64url(length) {\n    return new RegExp(`^[A-Za-z0-9_-]{${length}}$`);\n}", True, True, value_248, True)
        value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_251 = 27.0
        value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_251,))
        value_253 = _Cell(value_252)
        value_254 = _Vector([value_253], 1)
        local_t2p_l66_5e235f308e_254 = _Cell(value_254)
        value_256 = local_t2p_l66_5e235f308e_254
        value_257 = value_256
        value_258 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_249, value_250, value_257, "fixedBase64url", True, True)
        value_259 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_246, value_258, True)
        value_260 = state.global____npm_cache_packages_e149b34141797f1bdf_8e24c3bc0d
        value_260 = value_260._value if not value_260._state else value_260.get()
        value_261 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[0-9a-fA-F]{64}$/", True)
        value_262 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_260, value_261, True)
        value_263 = state.global____npm_cache_packages_e149b34141797f1bdf_4d09155e9d
        value_263 = value_263._value if not value_263._state else value_263.get()
        def value_264():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_264()
            return _Function(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c, invoke, clone, state._function_code(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c), (state, ))
        value_265 = value_264()
        value_266 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:10388", "fixedBase64", 2.0, "function fixedBase64(bodyLength, padding) {\n    return new RegExp(`^[A-Za-z0-9+/]{${bodyLength}}${padding}$`);\n}", True, True, value_265, True)
        value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_268 = 43.0
        value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_268,))
        value_270 = _Cell(value_269)
        value_271 = "="
        value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_271,))
        value_273 = _Cell(value_272)
        value_274 = _Vector([value_270, value_273], 2)
        local_t2p_l67_c324e1f797_274 = _Cell(value_274)
        value_276 = local_t2p_l67_c324e1f797_274
        value_277 = value_276
        value_278 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_266, value_267, value_277, "fixedBase64", True, True)
        value_279 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_263, value_278, True)
        value_280 = state.global____npm_cache_packages_e149b34141797f1bdf_61440c259a
        value_280 = value_280._value if not value_280._state else value_280.get()
        def value_281():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_281()
            return _Function(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2, invoke, clone, state._function_code(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2), (state, ))
        value_282 = value_281()
        value_283 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:10577", "fixedBase64url", 1.0, "function fixedBase64url(length) {\n    return new RegExp(`^[A-Za-z0-9_-]{${length}}$`);\n}", True, True, value_282, True)
        value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_285 = 43.0
        value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_285,))
        value_287 = _Cell(value_286)
        value_288 = _Vector([value_287], 1)
        local_t2p_l68_7c1e8a52bd_288 = _Cell(value_288)
        value_290 = local_t2p_l68_7c1e8a52bd_288
        value_291 = value_290
        value_292 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_283, value_284, value_291, "fixedBase64url", True, True)
        value_293 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_280, value_292, True)
        value_294 = state.global____npm_cache_packages_e149b34141797f1bdf_751993f028
        value_294 = value_294._value if not value_294._state else value_294.get()
        value_295 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[0-9a-fA-F]{96}$/", True)
        value_296 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_294, value_295, True)
        value_297 = state.global____npm_cache_packages_e149b34141797f1bdf_cdbfd3841d
        value_297 = value_297._value if not value_297._state else value_297.get()
        def value_298():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_298()
            return _Function(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c, invoke, clone, state._function_code(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c), (state, ))
        value_299 = value_298()
        value_300 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:10388", "fixedBase64", 2.0, "function fixedBase64(bodyLength, padding) {\n    return new RegExp(`^[A-Za-z0-9+/]{${bodyLength}}${padding}$`);\n}", True, True, value_299, True)
        value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_302 = 64.0
        value_303 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_302,))
        value_304 = _Cell(value_303)
        value_305 = ""
        value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_305,))
        value_307 = _Cell(value_306)
        value_308 = _Vector([value_304, value_307], 2)
        local_t2p_l69_b7c6e616fa_308 = _Cell(value_308)
        value_310 = local_t2p_l69_b7c6e616fa_308
        value_311 = value_310
        value_312 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_300, value_301, value_311, "fixedBase64", True, True)
        value_313 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_297, value_312, True)
        value_314 = state.global____npm_cache_packages_e149b34141797f1bdf_8148d91400
        value_314 = value_314._value if not value_314._state else value_314.get()
        def value_315():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_315()
            return _Function(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2, invoke, clone, state._function_code(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2), (state, ))
        value_316 = value_315()
        value_317 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:10577", "fixedBase64url", 1.0, "function fixedBase64url(length) {\n    return new RegExp(`^[A-Za-z0-9_-]{${length}}$`);\n}", True, True, value_316, True)
        value_318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_319 = 64.0
        value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_319,))
        value_321 = _Cell(value_320)
        value_322 = _Vector([value_321], 1)
        local_t2p_l70_df915044d4_322 = _Cell(value_322)
        value_324 = local_t2p_l70_df915044d4_322
        value_325 = value_324
        value_326 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_317, value_318, value_325, "fixedBase64url", True, True)
        value_327 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_314, value_326, True)
        value_328 = state.global____npm_cache_packages_e149b34141797f1bdf_f5368d6e56
        value_328 = value_328._value if not value_328._state else value_328.get()
        value_329 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^[0-9a-fA-F]{128}$/", True)
        value_330 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_328, value_329, True)
        value_331 = state.global____npm_cache_packages_e149b34141797f1bdf_eb5589fb9d
        value_331 = value_331._value if not value_331._state else value_331.get()
        def value_332():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_332()
            return _Function(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c, invoke, clone, state._function_code(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c), (state, ))
        value_333 = value_332()
        value_334 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:10388", "fixedBase64", 2.0, "function fixedBase64(bodyLength, padding) {\n    return new RegExp(`^[A-Za-z0-9+/]{${bodyLength}}${padding}$`);\n}", True, True, value_333, True)
        value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_336 = 86.0
        value_337 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_336,))
        value_338 = _Cell(value_337)
        value_339 = "=="
        value_340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_339,))
        value_341 = _Cell(value_340)
        value_342 = _Vector([value_338, value_341], 2)
        local_t2p_l71_410ee583b3_342 = _Cell(value_342)
        value_344 = local_t2p_l71_410ee583b3_342
        value_345 = value_344
        value_346 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_334, value_335, value_345, "fixedBase64", True, True)
        value_347 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_331, value_346, True)
        value_348 = state.global____npm_cache_packages_e149b34141797f1bdf_2cd0fe8dea
        value_348 = value_348._value if not value_348._state else value_348.get()
        def value_349():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_349()
            return _Function(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2, invoke, clone, state._function_code(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2), (state, ))
        value_350 = value_349()
        value_351 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:10577", "fixedBase64url", 1.0, "function fixedBase64url(length) {\n    return new RegExp(`^[A-Za-z0-9_-]{${length}}$`);\n}", True, True, value_350, True)
        value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_353 = 86.0
        value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_353,))
        value_355 = _Cell(value_354)
        value_356 = _Vector([value_355], 1)
        local_t2p_l72_8a8b358134_356 = _Cell(value_356)
        value_358 = local_t2p_l72_8a8b358134_356
        value_359 = value_358
        value_360 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_351, value_352, value_359, "fixedBase64url", True, True)
        value_361 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_348, value_360, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a706f0e632 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a706f0e632(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a706f0e632"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a706f0e632, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a706f0e632:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a706f0e632 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_cb7ffd156d
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eb4e9671e8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eb4e9671e8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eb4e9671e8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb4e9671e8, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb4e9671e8:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb4e9671e8 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_bf2aad49b3
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d0c3e7a32e = False
def fn____npm_cache_packages_e149b34141797f1bdf_d0c3e7a32e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d0c3e7a32e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0c3e7a32e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0c3e7a32e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0c3e7a32e = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "uuid4", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_22301146b8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_22301146b8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_22301146b8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_22301146b8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_22301146b8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_22301146b8 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "base64url", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1c9ce28eb5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1c9ce28eb5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1c9ce28eb5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c9ce28eb5, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c9ce28eb5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c9ce28eb5 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "currencyCode", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ef072ef1b2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ef072ef1b2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ef072ef1b2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef072ef1b2, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef072ef1b2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef072ef1b2 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_null", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_594f418258 = False
def fn____npm_cache_packages_e149b34141797f1bdf_594f418258(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_594f418258"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_594f418258, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_594f418258:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_594f418258 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sha1_hex", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_63bcb510d8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_63bcb510d8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_63bcb510d8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_63bcb510d8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_63bcb510d8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_63bcb510d8 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sha384_hex", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dfda415f26 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dfda415f26(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dfda415f26"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dfda415f26, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dfda415f26:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dfda415f26 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sha384_base64", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
