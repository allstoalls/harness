# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_aaeed721e2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aaeed721e2(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aaeed721e2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aaeed721e2, unit_0fd696333616, unit_232313f05355, unit_2ebef5f2b51b, unit_3f4e06fa61c5, unit_4d89f1d7a209, unit_84a3b08d1640, unit_8bbb157562b1, unit_9418e6777684, unit_b831b87eabba, unit_bfa99d506545, unit_d79bc5f7d0bd, unit_fa6768f26563, unit_fa6d08b650da
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aaeed721e2:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_7 as unit_2ebef5f2b51b
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_8 as unit_3f4e06fa61c5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_6 as unit_84a3b08d1640
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_c as unit_9418e6777684
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_b as unit_b831b87eabba
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_d as unit_bfa99d506545
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aaeed721e2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9bb73cf830.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("/^[cC][0-9a-z]{6,}$/")
                _stmt_stack[-1].append(value_3)
                value_4 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_7403b64ebb.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("/^[0-9a-z]+$/")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = state.global____npm_cache_packages_e149b34141797f1bdf_e19907607d.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("/^[0-7][0-9A-HJKMNP-TV-Za-hjkmnp-tv-z]{25}$/")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = state.global____npm_cache_packages_e149b34141797f1bdf_6990b5af50.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("/^[0-9a-vA-V]{20}$/")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = state.global____npm_cache_packages_e149b34141797f1bdf_0e7734d7ff.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("/^[A-Za-z0-9]{27}$/")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = state.global____npm_cache_packages_e149b34141797f1bdf_b3c54b583d.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("/^[a-zA-Z0-9_-]{21}$/")
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = state.global____npm_cache_packages_e149b34141797f1bdf_c5cc63e677.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("/^P(?:(\\d+W)|(?!.*W)(?=\\d|T\\d)(\\d+Y)?(\\d+M)?(\\d+D)?(T(?=\\d)(\\d+H)?(\\d+M)?(\\d+([.,]\\d+)?S)?)?)$/")
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = state.global____npm_cache_packages_e149b34141797f1bdf_c6fcf2d5a4.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("/^[-+]?P(?!$)(?:(?:[-+]?\\d+Y)|(?:[-+]?\\d+[.,]\\d+Y$))?(?:(?:[-+]?\\d+M)|(?:[-+]?\\d+[.,]\\d+M$))?(?:(?:[-+]?\\d+W)|(?:[-+]?\\d+[.,]\\d+W$))?(?:(?:[-+]?\\d+D)|(?:[-+]?\\d+[.,]\\d+D$))?(?:T(?=[\\d+-])(?:(?:[-+]?\\d+H)|(?:[-+]?\\d+[.,]\\d+H$))?(?:(?:[-+]?\\d+M)|(?:[-+]?\\d+[.,]\\d+M$))?(?:[-+]?\\d+(?:[.,]\\d+)?S)?)??$/")
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = state.global____npm_cache_packages_e149b34141797f1bdf_e75c696ace.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("/^([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})$/")
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = state.global____npm_cache_packages_e149b34141797f1bdf_007ffbd929.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("uuid")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(1.0)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("(version) => {\n    if (!version)\n        return /^([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-8][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}|00000000-0000-0000-0000-000000000000|ffffffff-ffff-ffff-ffff-ffffffffffff)$/;\n    return new RegExp(`^([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-${version}[0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12})$`);\n}")
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(False)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(True)
                _stmt_stack[-1].append(value_61)
                def value_62():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_815b8a539b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_62()
                    return _Function(unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_815b8a539b, invoke, clone, state._function_code(unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_815b8a539b), (state, ))
                value_63 = _roots.keep(value_62())
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_57, value_58, value_59, value_60, value_61, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = state.global____npm_cache_packages_e149b34141797f1bdf_cb7ffd156d.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = state.global____npm_cache_packages_e149b34141797f1bdf_007ffbd929.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("uuid")
                _stmt_stack[-1].append(value_72)
                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_71, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                with _roots.heap.scope_context:
                    try:
                        value_77 = 4.0
                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_77,))
                        value_79 = _Cell(value_78)
                        value_80 = _Vector([value_79], 1)
                        local_t2p_l59_1390630493_80 = _roots.bind(_Cell(value_80))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = _roots.keep(local_t2p_l59_1390630493_80)
                    value_83 = value_82
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("uuid")
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(True)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_74, value_76, value_84, value_85, value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_69, value_88)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_90 = state.global____npm_cache_packages_e149b34141797f1bdf_1ee61f8119.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = state.global____npm_cache_packages_e149b34141797f1bdf_007ffbd929.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell("uuid")
                _stmt_stack[-1].append(value_94)
                value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_93, value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                with _roots.heap.scope_context:
                    try:
                        value_99 = 6.0
                        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_99,))
                        value_101 = _Cell(value_100)
                        value_102 = _Vector([value_101], 1)
                        local_t2p_l60_9f8a8b22eb_102 = _roots.bind(_Cell(value_102))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_104 = _roots.keep(local_t2p_l60_9f8a8b22eb_102)
                    value_105 = value_104
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("uuid")
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(True)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_96, value_98, value_106, value_107, value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_91, value_110)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_112 = state.global____npm_cache_packages_e149b34141797f1bdf_3cc37c5725.get()
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = state.global____npm_cache_packages_e149b34141797f1bdf_007ffbd929.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell("uuid")
                _stmt_stack[-1].append(value_116)
                value_117 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_115, value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                with _roots.heap.scope_context:
                    try:
                        value_121 = 7.0
                        value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_121,))
                        value_123 = _Cell(value_122)
                        value_124 = _Vector([value_123], 1)
                        local_t2p_l61_2f58a2b6a6_124 = _roots.bind(_Cell(value_124))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_126 = _roots.keep(local_t2p_l61_2f58a2b6a6_124)
                    value_127 = value_126
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell("uuid")
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(True)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_118, value_120, value_128, value_129, value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_113, value_132)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_134 = state.global____npm_cache_packages_e149b34141797f1bdf_3f898a51bb.get()
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell("/^(?:[A-Za-z0-9_'+\\-]+\\.)*[A-Za-z0-9_'+\\-]*[A-Za-z0-9_+-]@(?:[A-Za-z0-9][A-Za-z0-9\\-]*\\.)+[A-Za-z]{2,}$/")
                _stmt_stack[-1].append(value_136)
                value_137 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_135, value_138)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_140 = state.global____npm_cache_packages_e149b34141797f1bdf_76f3c3ab7c.get()
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell("/^[a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$/")
                _stmt_stack[-1].append(value_142)
                value_143 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_141, value_144)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_146 = state.global____npm_cache_packages_e149b34141797f1bdf_b914cf68f7.get()
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell("/^(([^<>()\\[\\]\\\\.,;:\\s@\"]+(\\.[^<>()\\[\\]\\\\.,;:\\s@\"]+)*)|(\".+\"))@((\\[[0-9]{1,3}\\.[0-9]{1,3}\\.[0-9]{1,3}\\.[0-9]{1,3}])|(([a-zA-Z\\-0-9]+\\.)+[a-zA-Z]{2,}))$/")
                _stmt_stack[-1].append(value_148)
                value_149 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_147, value_150)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_152 = state.global____npm_cache_packages_e149b34141797f1bdf_a57056f289.get()
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell("/^[^\\s@\"]{1,64}@[^\\s@]{1,255}$/u")
                _stmt_stack[-1].append(value_154)
                value_155 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_153, value_156)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_158 = state.global____npm_cache_packages_e149b34141797f1bdf_20d56307a7.get()
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = state.global____npm_cache_packages_e149b34141797f1bdf_a57056f289.get()
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell("unicodeEmail")
                _stmt_stack[-1].append(value_162)
                value_163 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_161, value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_159, value_164)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_166 = state.global____npm_cache_packages_e149b34141797f1bdf_7271f33d7a.get()
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell("/^[a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$/")
                _stmt_stack[-1].append(value_168)
                value_169 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_167, value_170)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_172 = state.global____npm_cache_packages_e149b34141797f1bdf_07535703ec.get()
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = "^(?=[\\s\\S]*[\\p{Extended_Pictographic}\\p{Regional_Indicator}\\u20E3])[\\p{Extended_Pictographic}\\p{Emoji_Component}]+$"
                value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_173, value_176)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_178 = state.global____npm_cache_packages_e149b34141797f1bdf_1f42664699.get()
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell("/^(?:(?:25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])\\.){3}(?:25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])$/")
                _stmt_stack[-1].append(value_180)
                value_181 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_179, value_182)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_184 = state.global____npm_cache_packages_e149b34141797f1bdf_bdb18c8dc2.get()
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell("/^(([0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}|([0-9a-fA-F]{1,4}:){1,7}:|([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}|([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2}|([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3}|([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4}|([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5}|[0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6})|:((:[0-9a-fA-F]{1,4}){1,7}|:))$/")
                _stmt_stack[-1].append(value_186)
                value_187 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_185, value_188)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_190 = state.global____npm_cache_packages_e149b34141797f1bdf_bf2aad49b3.get()
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell("mac")
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(1.0)
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell("(delimiter) => {\n    const escapedDelim = util.escapeRegex(delimiter ?? \":\");\n    return new RegExp(`^(?:[0-9A-F]{2}${escapedDelim}){5}[0-9A-F]{2}$|^(?:[0-9a-f]{2}${escapedDelim}){5}[0-9a-f]{2}$`);\n}")
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(False)
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell(True)
                _stmt_stack[-1].append(value_196)
                def value_197():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_bfa99d506545.fn____npm_cache_packages_e149b34141797f1bdf_553dc35d59(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_197()
                    return _Function(unit_bfa99d506545.fn____npm_cache_packages_e149b34141797f1bdf_553dc35d59, invoke, clone, state._function_code(unit_bfa99d506545.fn____npm_cache_packages_e149b34141797f1bdf_553dc35d59), (state, ))
                value_198 = _roots.keep(value_197())
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_192, value_193, value_194, value_195, value_196, value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_191, value_201)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_203 = state.global____npm_cache_packages_e149b34141797f1bdf_da15a61342.get()
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell("/^((25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])\\.){3}(25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9][0-9]|[0-9])\\/([0-9]|[1-2][0-9]|3[0-2])$/")
                _stmt_stack[-1].append(value_205)
                value_206 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_204, value_207)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_209 = state.global____npm_cache_packages_e149b34141797f1bdf_501caa2d29.get()
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell("/^(([0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}|([0-9a-fA-F]{1,4}:){1,7}:|([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}|([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2}|([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3}|([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4}|([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5}|[0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6})|:((:[0-9a-fA-F]{1,4}){1,7}|:))\\/(12[0-8]|1[01][0-9]|[1-9]?[0-9])$/")
                _stmt_stack[-1].append(value_211)
                value_212 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_211)
                _stmt_stack[-1].append(value_212)
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_210, value_213)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_215 = state.global____npm_cache_packages_e149b34141797f1bdf_f9f14ba0e4.get()
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell("/^$|^(?:[0-9a-zA-Z+/]{4})*(?:(?:[0-9a-zA-Z+/]{2}==)|(?:[0-9a-zA-Z+/]{3}=))?$/")
                _stmt_stack[-1].append(value_217)
                value_218 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_217)
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_216, value_219)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_221 = state.global____npm_cache_packages_e149b34141797f1bdf_269b9a3516.get()
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = _Cell("/^(?:[A-Za-z0-9_-]{4})*(?:[A-Za-z0-9_-]{2,3})?$/")
                _stmt_stack[-1].append(value_223)
                value_224 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_222, value_225)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_227 = state.global____npm_cache_packages_e149b34141797f1bdf_838168de86.get()
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell(value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell("/^(?=.{1,253}\\.?$)[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\\.[a-zA-Z0-9](?:[-0-9a-zA-Z]{0,61}[0-9a-zA-Z])?)*\\.?$/")
                _stmt_stack[-1].append(value_229)
                value_230 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_228, value_231)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_233 = state.global____npm_cache_packages_e149b34141797f1bdf_7eefe2ad5c.get()
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell("/^(?=.{1,253}$)([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\\.)+[a-zA-Z]{2,63}$/")
                _stmt_stack[-1].append(value_235)
                value_236 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_235)
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_234, value_237)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_239 = state.global____npm_cache_packages_e149b34141797f1bdf_bc813496c6.get()
                _stmt_stack[-1].append(value_239)
                value_240 = _Cell(value_239)
                _stmt_stack[-1].append(value_240)
                value_241 = _Cell("/^https?$/")
                _stmt_stack[-1].append(value_241)
                value_242 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_240, value_243)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_245 = state.global____npm_cache_packages_e149b34141797f1bdf_2b6f4885aa.get()
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell(value_245)
                _stmt_stack[-1].append(value_246)
                value_247 = _Cell("/^\\+[1-9]\\d{6,14}$/")
                _stmt_stack[-1].append(value_247)
                value_248 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_247)
                _stmt_stack[-1].append(value_248)
                value_249 = _Cell(value_248)
                _stmt_stack[-1].append(value_249)
                value_250 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_246, value_249)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_251 = state.global____npm_cache_packages_e149b34141797f1bdf_7244fae0a1.get()
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell(value_251)
                _stmt_stack[-1].append(value_252)
                value_253 = _Cell("/^\\d(?:[ -]?\\d){11,18}$/")
                _stmt_stack[-1].append(value_253)
                value_254 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_253)
                _stmt_stack[-1].append(value_254)
                value_255 = _Cell(value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_252, value_255)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_257 = state.global____npm_cache_packages_e149b34141797f1bdf_fdae4d7c8f.get()
                _stmt_stack[-1].append(value_257)
                value_258 = _Cell(value_257)
                _stmt_stack[-1].append(value_258)
                value_259 = _Cell("/^(?:AED|AFN|ALL|AMD|AOA|ARS|AUD|AWG|AZN|BAM|BBD|BDT|BHD|BIF|BMD|BND|BOB|BOV|BRL|BSD|BTN|BWP|BYN|BZD|CAD|CDF|CHE|CHF|CHW|CLF|CLP|CNY|COP|COU|CRC|CUP|CVE|CZK|DJF|DKK|DOP|DZD|EGP|ERN|ETB|EUR|FJD|FKP|GBP|GEL|GHS|GIP|GMD|GNF|GTQ|GYD|HKD|HNL|HTG|HUF|IDR|ILS|INR|IQD|IRR|ISK|JMD|JOD|JPY|KES|KGS|KHR|KMF|KPW|KRW|KWD|KYD|KZT|LAK|LBP|LKR|LRD|LSL|LYD|MAD|MDL|MGA|MKD|MMK|MNT|MOP|MRU|MUR|MVR|MWK|MXN|MXV|MYR|MZN|NAD|NGN|NIO|NOK|NPR|NZD|OMR|PAB|PEN|PGK|PHP|PKR|PLN|PYG|QAR|RON|RSD|RUB|RWF|SAR|SBD|SCR|SDG|SEK|SGD|SHP|SLE|SOS|SRD|SSP|STN|SVC|SYP|SZL|THB|TJS|TMT|TND|TOP|TRY|TTD|TWD|TZS|UAH|UGX|USD|USN|UYI|UYU|UYW|UZS|VED|VES|VND|VUV|WST|XAD|XAF|XAG|XAU|XBA|XBB|XBC|XBD|XCD|XCG|XDR|XOF|XPD|XPF|XPT|XSU|XTS|XUA|XXX|YER|ZAR|ZMW|ZWG)$/")
                _stmt_stack[-1].append(value_259)
                value_260 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell(value_260)
                _stmt_stack[-1].append(value_261)
                value_262 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_258, value_261)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_263 = state.global____npm_cache_packages_e149b34141797f1bdf_52a3fd4cf7.get()
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell(value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = _Cell("/^[A-Z]{2}(?!00|01|99)\\d{2}[A-Z0-9]{11,30}$/")
                _stmt_stack[-1].append(value_265)
                value_266 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_265)
                _stmt_stack[-1].append(value_266)
                value_267 = _Cell(value_266)
                _stmt_stack[-1].append(value_267)
                value_268 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_264, value_267)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_269 = state.global____npm_cache_packages_e149b34141797f1bdf_24160ac99d.get()
                _stmt_stack[-1].append(value_269)
                value_270 = _Cell(value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = "(?:(?:\\d\\d[2468][048]|\\d\\d[13579][26]|\\d\\d0[48]|[02468][048]00|[13579][26]00)-02-29|\\d{4}-(?:(?:0[13578]|1[02])-(?:0[1-9]|[12]\\d|3[01])|(?:0[469]|11)-(?:0[1-9]|[12]\\d|30)|(?:02)-(?:0[1-9]|1\\d|2[0-8])))"
                value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_271,))
                _stmt_stack[-1].append(value_272)
                value_273 = _Cell(value_272)
                _stmt_stack[-1].append(value_273)
                value_274 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_270, value_273)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_275 = state.global____npm_cache_packages_e149b34141797f1bdf_a4e1996cbf.get()
                _stmt_stack[-1].append(value_275)
                value_276 = _Cell(value_275)
                _stmt_stack[-1].append(value_276)
                value_277 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:8081")
                _stmt_stack[-1].append(value_277)
                value_278 = _Cell("anchor")
                _stmt_stack[-1].append(value_278)
                value_279 = _Cell(1.0)
                _stmt_stack[-1].append(value_279)
                value_280 = _Cell("function anchor(source) {\n    return new RegExp(`^${source}$`);\n}")
                _stmt_stack[-1].append(value_280)
                value_281 = _Cell(True)
                _stmt_stack[-1].append(value_281)
                value_282 = _Cell(True)
                _stmt_stack[-1].append(value_282)
                def value_283():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_82fec1d0a7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_283()
                    return _Function(unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_82fec1d0a7, invoke, clone, state._function_code(unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_82fec1d0a7), (state, ))
                value_284 = _roots.keep(value_283())
                value_285 = _Cell(value_284)
                _stmt_stack[-1].append(value_285)
                value_286 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_277, value_278, value_279, value_280, value_281, value_282, value_285)
                _stmt_stack[-1].append(value_286)
                value_287 = _Cell(value_286)
                _stmt_stack[-1].append(value_287)
                value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_288)
                value_289 = _Cell(value_288)
                _stmt_stack[-1].append(value_289)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_290 = state.global____npm_cache_packages_e149b34141797f1bdf_24160ac99d.get()
                        _stmt_stack[-1].append(value_290)
                        value_291 = _Cell(value_290)
                        _stmt_stack[-1].append(value_291)
                        value_292 = _Cell("dateSource")
                        _stmt_stack[-1].append(value_292)
                        value_293 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_291, value_292)
                        _stmt_stack[-1].append(value_293)
                        value_294 = _Cell(value_293)
                        _stmt_stack[-1].append(value_294)
                        value_295 = _roots.keep(_Vector([value_294], 1))
                        local_t2p_l62_b3013a9588_295 = _roots.bind(_Cell(value_295))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_297 = _roots.keep(local_t2p_l62_b3013a9588_295)
                    value_298 = value_297
                value_299 = _Cell(value_298)
                _stmt_stack[-1].append(value_299)
                value_300 = _Cell("anchor")
                _stmt_stack[-1].append(value_300)
                value_301 = _Cell(True)
                _stmt_stack[-1].append(value_301)
                value_302 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_287, value_289, value_299, value_300, value_301)
                _stmt_stack[-1].append(value_302)
                value_303 = _Cell(value_302)
                _stmt_stack[-1].append(value_303)
                value_304 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_276, value_303)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_305 = state.global____npm_cache_packages_e149b34141797f1bdf_42216d2507.get()
                _stmt_stack[-1].append(value_305)
                value_306 = _Cell(value_305)
                _stmt_stack[-1].append(value_306)
                value_307 = _Cell("/^[\\s\\S]{0,}$/")
                _stmt_stack[-1].append(value_307)
                value_308 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_307)
                _stmt_stack[-1].append(value_308)
                value_309 = _Cell(value_308)
                _stmt_stack[-1].append(value_309)
                value_310 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_306, value_309)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_311 = state.global____npm_cache_packages_e149b34141797f1bdf_34f33eb323.get()
                _stmt_stack[-1].append(value_311)
                value_312 = _Cell(value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = _Cell("string")
                _stmt_stack[-1].append(value_313)
                value_314 = _Cell(1.0)
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell("(params) => {\n    const regex = params ? `[\\\\s\\\\S]{${params?.minimum ?? 0},${params?.maximum ?? \"\"}}` : `[\\\\s\\\\S]*`;\n    return new RegExp(`^${regex}$`);\n}")
                _stmt_stack[-1].append(value_315)
                value_316 = _Cell(False)
                _stmt_stack[-1].append(value_316)
                value_317 = _Cell(True)
                _stmt_stack[-1].append(value_317)
                def value_318():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b831b87eabba.fn____npm_cache_packages_e149b34141797f1bdf_8c0596cb05(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_318()
                    return _Function(unit_b831b87eabba.fn____npm_cache_packages_e149b34141797f1bdf_8c0596cb05, invoke, clone, state._function_code(unit_b831b87eabba.fn____npm_cache_packages_e149b34141797f1bdf_8c0596cb05), (state, ))
                value_319 = _roots.keep(value_318())
                value_320 = _Cell(value_319)
                _stmt_stack[-1].append(value_320)
                value_321 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_313, value_314, value_315, value_316, value_317, value_320)
                _stmt_stack[-1].append(value_321)
                value_322 = _Cell(value_321)
                _stmt_stack[-1].append(value_322)
                value_323 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_312, value_322)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_324 = state.global____npm_cache_packages_e149b34141797f1bdf_7bae42a2c2.get()
                _stmt_stack[-1].append(value_324)
                value_325 = _Cell(value_324)
                _stmt_stack[-1].append(value_325)
                value_326 = _Cell("/^-?\\d+n?$/")
                _stmt_stack[-1].append(value_326)
                value_327 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_326)
                _stmt_stack[-1].append(value_327)
                value_328 = _Cell(value_327)
                _stmt_stack[-1].append(value_328)
                value_329 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_325, value_328)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_330 = state.global____npm_cache_packages_e149b34141797f1bdf_02f674a6ac.get()
                _stmt_stack[-1].append(value_330)
                value_331 = _Cell(value_330)
                _stmt_stack[-1].append(value_331)
                value_332 = _Cell("/^-?\\d+$/")
                _stmt_stack[-1].append(value_332)
                value_333 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_332)
                _stmt_stack[-1].append(value_333)
                value_334 = _Cell(value_333)
                _stmt_stack[-1].append(value_334)
                value_335 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_331, value_334)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_336 = state.global____npm_cache_packages_e149b34141797f1bdf_8b70c589cd.get()
                _stmt_stack[-1].append(value_336)
                value_337 = _Cell(value_336)
                _stmt_stack[-1].append(value_337)
                value_338 = _Cell("/^-?\\d+(?:\\.\\d+)?$/")
                _stmt_stack[-1].append(value_338)
                value_339 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_338)
                _stmt_stack[-1].append(value_339)
                value_340 = _Cell(value_339)
                _stmt_stack[-1].append(value_340)
                value_341 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_337, value_340)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_342 = state.global____npm_cache_packages_e149b34141797f1bdf_16fed304f5.get()
                _stmt_stack[-1].append(value_342)
                value_343 = _Cell(value_342)
                _stmt_stack[-1].append(value_343)
                value_344 = _Cell("/^(?:true|false)$/i")
                _stmt_stack[-1].append(value_344)
                value_345 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_344)
                _stmt_stack[-1].append(value_345)
                value_346 = _Cell(value_345)
                _stmt_stack[-1].append(value_346)
                value_347 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_343, value_346)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_348 = state.global____npm_cache_packages_e149b34141797f1bdf_6899f0039f.get()
                _stmt_stack[-1].append(value_348)
                value_349 = _Cell(value_348)
                _stmt_stack[-1].append(value_349)
                value_350 = _Cell("/^null$/i")
                _stmt_stack[-1].append(value_350)
                value_351 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_350)
                _stmt_stack[-1].append(value_351)
                value_352 = _Cell(value_351)
                _stmt_stack[-1].append(value_352)
                value_353 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_349, value_352)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_354 = state.global____npm_cache_packages_e149b34141797f1bdf_c5ffcd2bcb.get()
                _stmt_stack[-1].append(value_354)
                value_355 = _Cell(value_354)
                _stmt_stack[-1].append(value_355)
                value_356 = _Cell("/^undefined$/i")
                _stmt_stack[-1].append(value_356)
                value_357 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_356)
                _stmt_stack[-1].append(value_357)
                value_358 = _Cell(value_357)
                _stmt_stack[-1].append(value_358)
                value_359 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_355, value_358)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_360 = state.global____npm_cache_packages_e149b34141797f1bdf_d6ca96930e.get()
                _stmt_stack[-1].append(value_360)
                value_361 = _Cell(value_360)
                _stmt_stack[-1].append(value_361)
                value_362 = _Cell("/^[^A-Z]*$/")
                _stmt_stack[-1].append(value_362)
                value_363 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_362)
                _stmt_stack[-1].append(value_363)
                value_364 = _Cell(value_363)
                _stmt_stack[-1].append(value_364)
                value_365 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_361, value_364)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_366 = state.global____npm_cache_packages_e149b34141797f1bdf_a3468c81be.get()
                _stmt_stack[-1].append(value_366)
                value_367 = _Cell(value_366)
                _stmt_stack[-1].append(value_367)
                value_368 = _Cell("/^[^a-z]*$/")
                _stmt_stack[-1].append(value_368)
                value_369 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_368)
                _stmt_stack[-1].append(value_369)
                value_370 = _Cell(value_369)
                _stmt_stack[-1].append(value_370)
                value_371 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_367, value_370)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_372 = state.global____npm_cache_packages_e149b34141797f1bdf_2c6f004111.get()
                _stmt_stack[-1].append(value_372)
                value_373 = _Cell(value_372)
                _stmt_stack[-1].append(value_373)
                value_374 = _Cell("/^[0-9a-fA-F]*$/")
                _stmt_stack[-1].append(value_374)
                value_375 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_374)
                _stmt_stack[-1].append(value_375)
                value_376 = _Cell(value_375)
                _stmt_stack[-1].append(value_376)
                value_377 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_373, value_376)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_378 = state.global____npm_cache_packages_e149b34141797f1bdf_58ce58ffe8.get()
                _stmt_stack[-1].append(value_378)
                value_379 = _Cell(value_378)
                _stmt_stack[-1].append(value_379)
                value_380 = _Cell("/^[0-9a-fA-F]{32}$/")
                _stmt_stack[-1].append(value_380)
                value_381 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_380)
                _stmt_stack[-1].append(value_381)
                value_382 = _Cell(value_381)
                _stmt_stack[-1].append(value_382)
                value_383 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_379, value_382)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_384 = state.global____npm_cache_packages_e149b34141797f1bdf_f956e1233c.get()
                _stmt_stack[-1].append(value_384)
                value_385 = _Cell(value_384)
                _stmt_stack[-1].append(value_385)
                value_386 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:10388")
                _stmt_stack[-1].append(value_386)
                value_387 = _Cell("fixedBase64")
                _stmt_stack[-1].append(value_387)
                value_388 = _Cell(2.0)
                _stmt_stack[-1].append(value_388)
                value_389 = _Cell("function fixedBase64(bodyLength, padding) {\n    return new RegExp(`^[A-Za-z0-9+/]{${bodyLength}}${padding}$`);\n}")
                _stmt_stack[-1].append(value_389)
                value_390 = _Cell(True)
                _stmt_stack[-1].append(value_390)
                value_391 = _Cell(True)
                _stmt_stack[-1].append(value_391)
                def value_392():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_392()
                    return _Function(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c, invoke, clone, state._function_code(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c), (state, ))
                value_393 = _roots.keep(value_392())
                value_394 = _Cell(value_393)
                _stmt_stack[-1].append(value_394)
                value_395 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_386, value_387, value_388, value_389, value_390, value_391, value_394)
                _stmt_stack[-1].append(value_395)
                value_396 = _Cell(value_395)
                _stmt_stack[-1].append(value_396)
                value_397 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_397)
                value_398 = _Cell(value_397)
                _stmt_stack[-1].append(value_398)
                with _roots.heap.scope_context:
                    try:
                        value_399 = 22.0
                        value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_399,))
                        value_401 = _Cell(value_400)
                        value_402 = "=="
                        value_403 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_402,))
                        value_404 = _Cell(value_403)
                        value_405 = _Vector([value_401, value_404], 2)
                        local_t2p_l63_db453540ac_405 = _roots.bind(_Cell(value_405))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_407 = _roots.keep(local_t2p_l63_db453540ac_405)
                    value_408 = value_407
                value_409 = _Cell(value_408)
                _stmt_stack[-1].append(value_409)
                value_410 = _Cell("fixedBase64")
                _stmt_stack[-1].append(value_410)
                value_411 = _Cell(True)
                _stmt_stack[-1].append(value_411)
                value_412 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_396, value_398, value_409, value_410, value_411)
                _stmt_stack[-1].append(value_412)
                value_413 = _Cell(value_412)
                _stmt_stack[-1].append(value_413)
                value_414 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_385, value_413)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_415 = state.global____npm_cache_packages_e149b34141797f1bdf_57029946c7.get()
                _stmt_stack[-1].append(value_415)
                value_416 = _Cell(value_415)
                _stmt_stack[-1].append(value_416)
                value_417 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:10577")
                _stmt_stack[-1].append(value_417)
                value_418 = _Cell("fixedBase64url")
                _stmt_stack[-1].append(value_418)
                value_419 = _Cell(1.0)
                _stmt_stack[-1].append(value_419)
                value_420 = _Cell("function fixedBase64url(length) {\n    return new RegExp(`^[A-Za-z0-9_-]{${length}}$`);\n}")
                _stmt_stack[-1].append(value_420)
                value_421 = _Cell(True)
                _stmt_stack[-1].append(value_421)
                value_422 = _Cell(True)
                _stmt_stack[-1].append(value_422)
                def value_423():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_423()
                    return _Function(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2, invoke, clone, state._function_code(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2), (state, ))
                value_424 = _roots.keep(value_423())
                value_425 = _Cell(value_424)
                _stmt_stack[-1].append(value_425)
                value_426 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_417, value_418, value_419, value_420, value_421, value_422, value_425)
                _stmt_stack[-1].append(value_426)
                value_427 = _Cell(value_426)
                _stmt_stack[-1].append(value_427)
                value_428 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_428)
                value_429 = _Cell(value_428)
                _stmt_stack[-1].append(value_429)
                with _roots.heap.scope_context:
                    try:
                        value_430 = 22.0
                        value_431 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_430,))
                        value_432 = _Cell(value_431)
                        value_433 = _Vector([value_432], 1)
                        local_t2p_l64_adcd6ff785_433 = _roots.bind(_Cell(value_433))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_435 = _roots.keep(local_t2p_l64_adcd6ff785_433)
                    value_436 = value_435
                value_437 = _Cell(value_436)
                _stmt_stack[-1].append(value_437)
                value_438 = _Cell("fixedBase64url")
                _stmt_stack[-1].append(value_438)
                value_439 = _Cell(True)
                _stmt_stack[-1].append(value_439)
                value_440 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_427, value_429, value_437, value_438, value_439)
                _stmt_stack[-1].append(value_440)
                value_441 = _Cell(value_440)
                _stmt_stack[-1].append(value_441)
                value_442 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_416, value_441)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_443 = state.global____npm_cache_packages_e149b34141797f1bdf_2e41fedc91.get()
                _stmt_stack[-1].append(value_443)
                value_444 = _Cell(value_443)
                _stmt_stack[-1].append(value_444)
                value_445 = _Cell("/^[0-9a-fA-F]{40}$/")
                _stmt_stack[-1].append(value_445)
                value_446 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_445)
                _stmt_stack[-1].append(value_446)
                value_447 = _Cell(value_446)
                _stmt_stack[-1].append(value_447)
                value_448 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_444, value_447)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_449 = state.global____npm_cache_packages_e149b34141797f1bdf_c9d875eeee.get()
                _stmt_stack[-1].append(value_449)
                value_450 = _Cell(value_449)
                _stmt_stack[-1].append(value_450)
                value_451 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:10388")
                _stmt_stack[-1].append(value_451)
                value_452 = _Cell("fixedBase64")
                _stmt_stack[-1].append(value_452)
                value_453 = _Cell(2.0)
                _stmt_stack[-1].append(value_453)
                value_454 = _Cell("function fixedBase64(bodyLength, padding) {\n    return new RegExp(`^[A-Za-z0-9+/]{${bodyLength}}${padding}$`);\n}")
                _stmt_stack[-1].append(value_454)
                value_455 = _Cell(True)
                _stmt_stack[-1].append(value_455)
                value_456 = _Cell(True)
                _stmt_stack[-1].append(value_456)
                def value_457():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_457()
                    return _Function(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c, invoke, clone, state._function_code(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c), (state, ))
                value_458 = _roots.keep(value_457())
                value_459 = _Cell(value_458)
                _stmt_stack[-1].append(value_459)
                value_460 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_451, value_452, value_453, value_454, value_455, value_456, value_459)
                _stmt_stack[-1].append(value_460)
                value_461 = _Cell(value_460)
                _stmt_stack[-1].append(value_461)
                value_462 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_462)
                value_463 = _Cell(value_462)
                _stmt_stack[-1].append(value_463)
                with _roots.heap.scope_context:
                    try:
                        value_464 = 27.0
                        value_465 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_464,))
                        value_466 = _Cell(value_465)
                        value_467 = "="
                        value_468 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_467,))
                        value_469 = _Cell(value_468)
                        value_470 = _Vector([value_466, value_469], 2)
                        local_t2p_l65_f9c133897b_470 = _roots.bind(_Cell(value_470))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_472 = _roots.keep(local_t2p_l65_f9c133897b_470)
                    value_473 = value_472
                value_474 = _Cell(value_473)
                _stmt_stack[-1].append(value_474)
                value_475 = _Cell("fixedBase64")
                _stmt_stack[-1].append(value_475)
                value_476 = _Cell(True)
                _stmt_stack[-1].append(value_476)
                value_477 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_461, value_463, value_474, value_475, value_476)
                _stmt_stack[-1].append(value_477)
                value_478 = _Cell(value_477)
                _stmt_stack[-1].append(value_478)
                value_479 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_450, value_478)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_480 = state.global____npm_cache_packages_e149b34141797f1bdf_259c27839a.get()
                _stmt_stack[-1].append(value_480)
                value_481 = _Cell(value_480)
                _stmt_stack[-1].append(value_481)
                value_482 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:10577")
                _stmt_stack[-1].append(value_482)
                value_483 = _Cell("fixedBase64url")
                _stmt_stack[-1].append(value_483)
                value_484 = _Cell(1.0)
                _stmt_stack[-1].append(value_484)
                value_485 = _Cell("function fixedBase64url(length) {\n    return new RegExp(`^[A-Za-z0-9_-]{${length}}$`);\n}")
                _stmt_stack[-1].append(value_485)
                value_486 = _Cell(True)
                _stmt_stack[-1].append(value_486)
                value_487 = _Cell(True)
                _stmt_stack[-1].append(value_487)
                def value_488():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_488()
                    return _Function(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2, invoke, clone, state._function_code(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2), (state, ))
                value_489 = _roots.keep(value_488())
                value_490 = _Cell(value_489)
                _stmt_stack[-1].append(value_490)
                value_491 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_482, value_483, value_484, value_485, value_486, value_487, value_490)
                _stmt_stack[-1].append(value_491)
                value_492 = _Cell(value_491)
                _stmt_stack[-1].append(value_492)
                value_493 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_493)
                value_494 = _Cell(value_493)
                _stmt_stack[-1].append(value_494)
                with _roots.heap.scope_context:
                    try:
                        value_495 = 27.0
                        value_496 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_495,))
                        value_497 = _Cell(value_496)
                        value_498 = _Vector([value_497], 1)
                        local_t2p_l66_5e235f308e_498 = _roots.bind(_Cell(value_498))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_500 = _roots.keep(local_t2p_l66_5e235f308e_498)
                    value_501 = value_500
                value_502 = _Cell(value_501)
                _stmt_stack[-1].append(value_502)
                value_503 = _Cell("fixedBase64url")
                _stmt_stack[-1].append(value_503)
                value_504 = _Cell(True)
                _stmt_stack[-1].append(value_504)
                value_505 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_492, value_494, value_502, value_503, value_504)
                _stmt_stack[-1].append(value_505)
                value_506 = _Cell(value_505)
                _stmt_stack[-1].append(value_506)
                value_507 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_481, value_506)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_508 = state.global____npm_cache_packages_e149b34141797f1bdf_8e24c3bc0d.get()
                _stmt_stack[-1].append(value_508)
                value_509 = _Cell(value_508)
                _stmt_stack[-1].append(value_509)
                value_510 = _Cell("/^[0-9a-fA-F]{64}$/")
                _stmt_stack[-1].append(value_510)
                value_511 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_510)
                _stmt_stack[-1].append(value_511)
                value_512 = _Cell(value_511)
                _stmt_stack[-1].append(value_512)
                value_513 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_509, value_512)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_514 = state.global____npm_cache_packages_e149b34141797f1bdf_4d09155e9d.get()
                _stmt_stack[-1].append(value_514)
                value_515 = _Cell(value_514)
                _stmt_stack[-1].append(value_515)
                value_516 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:10388")
                _stmt_stack[-1].append(value_516)
                value_517 = _Cell("fixedBase64")
                _stmt_stack[-1].append(value_517)
                value_518 = _Cell(2.0)
                _stmt_stack[-1].append(value_518)
                value_519 = _Cell("function fixedBase64(bodyLength, padding) {\n    return new RegExp(`^[A-Za-z0-9+/]{${bodyLength}}${padding}$`);\n}")
                _stmt_stack[-1].append(value_519)
                value_520 = _Cell(True)
                _stmt_stack[-1].append(value_520)
                value_521 = _Cell(True)
                _stmt_stack[-1].append(value_521)
                def value_522():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_522()
                    return _Function(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c, invoke, clone, state._function_code(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c), (state, ))
                value_523 = _roots.keep(value_522())
                value_524 = _Cell(value_523)
                _stmt_stack[-1].append(value_524)
                value_525 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_516, value_517, value_518, value_519, value_520, value_521, value_524)
                _stmt_stack[-1].append(value_525)
                value_526 = _Cell(value_525)
                _stmt_stack[-1].append(value_526)
                value_527 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_527)
                value_528 = _Cell(value_527)
                _stmt_stack[-1].append(value_528)
                with _roots.heap.scope_context:
                    try:
                        value_529 = 43.0
                        value_530 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_529,))
                        value_531 = _Cell(value_530)
                        value_532 = "="
                        value_533 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_532,))
                        value_534 = _Cell(value_533)
                        value_535 = _Vector([value_531, value_534], 2)
                        local_t2p_l67_c324e1f797_535 = _roots.bind(_Cell(value_535))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_537 = _roots.keep(local_t2p_l67_c324e1f797_535)
                    value_538 = value_537
                value_539 = _Cell(value_538)
                _stmt_stack[-1].append(value_539)
                value_540 = _Cell("fixedBase64")
                _stmt_stack[-1].append(value_540)
                value_541 = _Cell(True)
                _stmt_stack[-1].append(value_541)
                value_542 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_526, value_528, value_539, value_540, value_541)
                _stmt_stack[-1].append(value_542)
                value_543 = _Cell(value_542)
                _stmt_stack[-1].append(value_543)
                value_544 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_515, value_543)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_545 = state.global____npm_cache_packages_e149b34141797f1bdf_61440c259a.get()
                _stmt_stack[-1].append(value_545)
                value_546 = _Cell(value_545)
                _stmt_stack[-1].append(value_546)
                value_547 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:10577")
                _stmt_stack[-1].append(value_547)
                value_548 = _Cell("fixedBase64url")
                _stmt_stack[-1].append(value_548)
                value_549 = _Cell(1.0)
                _stmt_stack[-1].append(value_549)
                value_550 = _Cell("function fixedBase64url(length) {\n    return new RegExp(`^[A-Za-z0-9_-]{${length}}$`);\n}")
                _stmt_stack[-1].append(value_550)
                value_551 = _Cell(True)
                _stmt_stack[-1].append(value_551)
                value_552 = _Cell(True)
                _stmt_stack[-1].append(value_552)
                def value_553():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_553()
                    return _Function(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2, invoke, clone, state._function_code(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2), (state, ))
                value_554 = _roots.keep(value_553())
                value_555 = _Cell(value_554)
                _stmt_stack[-1].append(value_555)
                value_556 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_547, value_548, value_549, value_550, value_551, value_552, value_555)
                _stmt_stack[-1].append(value_556)
                value_557 = _Cell(value_556)
                _stmt_stack[-1].append(value_557)
                value_558 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_558)
                value_559 = _Cell(value_558)
                _stmt_stack[-1].append(value_559)
                with _roots.heap.scope_context:
                    try:
                        value_560 = 43.0
                        value_561 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_560,))
                        value_562 = _Cell(value_561)
                        value_563 = _Vector([value_562], 1)
                        local_t2p_l68_7c1e8a52bd_563 = _roots.bind(_Cell(value_563))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_565 = _roots.keep(local_t2p_l68_7c1e8a52bd_563)
                    value_566 = value_565
                value_567 = _Cell(value_566)
                _stmt_stack[-1].append(value_567)
                value_568 = _Cell("fixedBase64url")
                _stmt_stack[-1].append(value_568)
                value_569 = _Cell(True)
                _stmt_stack[-1].append(value_569)
                value_570 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_557, value_559, value_567, value_568, value_569)
                _stmt_stack[-1].append(value_570)
                value_571 = _Cell(value_570)
                _stmt_stack[-1].append(value_571)
                value_572 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_546, value_571)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_573 = state.global____npm_cache_packages_e149b34141797f1bdf_751993f028.get()
                _stmt_stack[-1].append(value_573)
                value_574 = _Cell(value_573)
                _stmt_stack[-1].append(value_574)
                value_575 = _Cell("/^[0-9a-fA-F]{96}$/")
                _stmt_stack[-1].append(value_575)
                value_576 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_575)
                _stmt_stack[-1].append(value_576)
                value_577 = _Cell(value_576)
                _stmt_stack[-1].append(value_577)
                value_578 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_574, value_577)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_579 = state.global____npm_cache_packages_e149b34141797f1bdf_cdbfd3841d.get()
                _stmt_stack[-1].append(value_579)
                value_580 = _Cell(value_579)
                _stmt_stack[-1].append(value_580)
                value_581 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:10388")
                _stmt_stack[-1].append(value_581)
                value_582 = _Cell("fixedBase64")
                _stmt_stack[-1].append(value_582)
                value_583 = _Cell(2.0)
                _stmt_stack[-1].append(value_583)
                value_584 = _Cell("function fixedBase64(bodyLength, padding) {\n    return new RegExp(`^[A-Za-z0-9+/]{${bodyLength}}${padding}$`);\n}")
                _stmt_stack[-1].append(value_584)
                value_585 = _Cell(True)
                _stmt_stack[-1].append(value_585)
                value_586 = _Cell(True)
                _stmt_stack[-1].append(value_586)
                def value_587():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_587()
                    return _Function(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c, invoke, clone, state._function_code(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c), (state, ))
                value_588 = _roots.keep(value_587())
                value_589 = _Cell(value_588)
                _stmt_stack[-1].append(value_589)
                value_590 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_581, value_582, value_583, value_584, value_585, value_586, value_589)
                _stmt_stack[-1].append(value_590)
                value_591 = _Cell(value_590)
                _stmt_stack[-1].append(value_591)
                value_592 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_592)
                value_593 = _Cell(value_592)
                _stmt_stack[-1].append(value_593)
                with _roots.heap.scope_context:
                    try:
                        value_594 = 64.0
                        value_595 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_594,))
                        value_596 = _Cell(value_595)
                        value_597 = ""
                        value_598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_597,))
                        value_599 = _Cell(value_598)
                        value_600 = _Vector([value_596, value_599], 2)
                        local_t2p_l69_b7c6e616fa_600 = _roots.bind(_Cell(value_600))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_602 = _roots.keep(local_t2p_l69_b7c6e616fa_600)
                    value_603 = value_602
                value_604 = _Cell(value_603)
                _stmt_stack[-1].append(value_604)
                value_605 = _Cell("fixedBase64")
                _stmt_stack[-1].append(value_605)
                value_606 = _Cell(True)
                _stmt_stack[-1].append(value_606)
                value_607 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_591, value_593, value_604, value_605, value_606)
                _stmt_stack[-1].append(value_607)
                value_608 = _Cell(value_607)
                _stmt_stack[-1].append(value_608)
                value_609 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_580, value_608)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_610 = state.global____npm_cache_packages_e149b34141797f1bdf_8148d91400.get()
                _stmt_stack[-1].append(value_610)
                value_611 = _Cell(value_610)
                _stmt_stack[-1].append(value_611)
                value_612 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:10577")
                _stmt_stack[-1].append(value_612)
                value_613 = _Cell("fixedBase64url")
                _stmt_stack[-1].append(value_613)
                value_614 = _Cell(1.0)
                _stmt_stack[-1].append(value_614)
                value_615 = _Cell("function fixedBase64url(length) {\n    return new RegExp(`^[A-Za-z0-9_-]{${length}}$`);\n}")
                _stmt_stack[-1].append(value_615)
                value_616 = _Cell(True)
                _stmt_stack[-1].append(value_616)
                value_617 = _Cell(True)
                _stmt_stack[-1].append(value_617)
                def value_618():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_618()
                    return _Function(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2, invoke, clone, state._function_code(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2), (state, ))
                value_619 = _roots.keep(value_618())
                value_620 = _Cell(value_619)
                _stmt_stack[-1].append(value_620)
                value_621 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_612, value_613, value_614, value_615, value_616, value_617, value_620)
                _stmt_stack[-1].append(value_621)
                value_622 = _Cell(value_621)
                _stmt_stack[-1].append(value_622)
                value_623 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_623)
                value_624 = _Cell(value_623)
                _stmt_stack[-1].append(value_624)
                with _roots.heap.scope_context:
                    try:
                        value_625 = 64.0
                        value_626 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_625,))
                        value_627 = _Cell(value_626)
                        value_628 = _Vector([value_627], 1)
                        local_t2p_l70_df915044d4_628 = _roots.bind(_Cell(value_628))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_630 = _roots.keep(local_t2p_l70_df915044d4_628)
                    value_631 = value_630
                value_632 = _Cell(value_631)
                _stmt_stack[-1].append(value_632)
                value_633 = _Cell("fixedBase64url")
                _stmt_stack[-1].append(value_633)
                value_634 = _Cell(True)
                _stmt_stack[-1].append(value_634)
                value_635 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_622, value_624, value_632, value_633, value_634)
                _stmt_stack[-1].append(value_635)
                value_636 = _Cell(value_635)
                _stmt_stack[-1].append(value_636)
                value_637 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_611, value_636)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_638 = state.global____npm_cache_packages_e149b34141797f1bdf_f5368d6e56.get()
                _stmt_stack[-1].append(value_638)
                value_639 = _Cell(value_638)
                _stmt_stack[-1].append(value_639)
                value_640 = _Cell("/^[0-9a-fA-F]{128}$/")
                _stmt_stack[-1].append(value_640)
                value_641 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_640)
                _stmt_stack[-1].append(value_641)
                value_642 = _Cell(value_641)
                _stmt_stack[-1].append(value_642)
                value_643 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_639, value_642)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_644 = state.global____npm_cache_packages_e149b34141797f1bdf_eb5589fb9d.get()
                _stmt_stack[-1].append(value_644)
                value_645 = _Cell(value_644)
                _stmt_stack[-1].append(value_645)
                value_646 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:10388")
                _stmt_stack[-1].append(value_646)
                value_647 = _Cell("fixedBase64")
                _stmt_stack[-1].append(value_647)
                value_648 = _Cell(2.0)
                _stmt_stack[-1].append(value_648)
                value_649 = _Cell("function fixedBase64(bodyLength, padding) {\n    return new RegExp(`^[A-Za-z0-9+/]{${bodyLength}}${padding}$`);\n}")
                _stmt_stack[-1].append(value_649)
                value_650 = _Cell(True)
                _stmt_stack[-1].append(value_650)
                value_651 = _Cell(True)
                _stmt_stack[-1].append(value_651)
                def value_652():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_652()
                    return _Function(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c, invoke, clone, state._function_code(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_f2515e659c), (state, ))
                value_653 = _roots.keep(value_652())
                value_654 = _Cell(value_653)
                _stmt_stack[-1].append(value_654)
                value_655 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_646, value_647, value_648, value_649, value_650, value_651, value_654)
                _stmt_stack[-1].append(value_655)
                value_656 = _Cell(value_655)
                _stmt_stack[-1].append(value_656)
                value_657 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_657)
                value_658 = _Cell(value_657)
                _stmt_stack[-1].append(value_658)
                with _roots.heap.scope_context:
                    try:
                        value_659 = 86.0
                        value_660 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_659,))
                        value_661 = _Cell(value_660)
                        value_662 = "=="
                        value_663 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_662,))
                        value_664 = _Cell(value_663)
                        value_665 = _Vector([value_661, value_664], 2)
                        local_t2p_l71_410ee583b3_665 = _roots.bind(_Cell(value_665))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_667 = _roots.keep(local_t2p_l71_410ee583b3_665)
                    value_668 = value_667
                value_669 = _Cell(value_668)
                _stmt_stack[-1].append(value_669)
                value_670 = _Cell("fixedBase64")
                _stmt_stack[-1].append(value_670)
                value_671 = _Cell(True)
                _stmt_stack[-1].append(value_671)
                value_672 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_656, value_658, value_669, value_670, value_671)
                _stmt_stack[-1].append(value_672)
                value_673 = _Cell(value_672)
                _stmt_stack[-1].append(value_673)
                value_674 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_645, value_673)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_675 = state.global____npm_cache_packages_e149b34141797f1bdf_2cd0fe8dea.get()
                _stmt_stack[-1].append(value_675)
                value_676 = _Cell(value_675)
                _stmt_stack[-1].append(value_676)
                value_677 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:10577")
                _stmt_stack[-1].append(value_677)
                value_678 = _Cell("fixedBase64url")
                _stmt_stack[-1].append(value_678)
                value_679 = _Cell(1.0)
                _stmt_stack[-1].append(value_679)
                value_680 = _Cell("function fixedBase64url(length) {\n    return new RegExp(`^[A-Za-z0-9_-]{${length}}$`);\n}")
                _stmt_stack[-1].append(value_680)
                value_681 = _Cell(True)
                _stmt_stack[-1].append(value_681)
                value_682 = _Cell(True)
                _stmt_stack[-1].append(value_682)
                def value_683():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_683()
                    return _Function(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2, invoke, clone, state._function_code(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_8f30de33d2), (state, ))
                value_684 = _roots.keep(value_683())
                value_685 = _Cell(value_684)
                _stmt_stack[-1].append(value_685)
                value_686 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_677, value_678, value_679, value_680, value_681, value_682, value_685)
                _stmt_stack[-1].append(value_686)
                value_687 = _Cell(value_686)
                _stmt_stack[-1].append(value_687)
                value_688 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_688)
                value_689 = _Cell(value_688)
                _stmt_stack[-1].append(value_689)
                with _roots.heap.scope_context:
                    try:
                        value_690 = 86.0
                        value_691 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_690,))
                        value_692 = _Cell(value_691)
                        value_693 = _Vector([value_692], 1)
                        local_t2p_l72_8a8b358134_693 = _roots.bind(_Cell(value_693))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_695 = _roots.keep(local_t2p_l72_8a8b358134_693)
                    value_696 = value_695
                value_697 = _Cell(value_696)
                _stmt_stack[-1].append(value_697)
                value_698 = _Cell("fixedBase64url")
                _stmt_stack[-1].append(value_698)
                value_699 = _Cell(True)
                _stmt_stack[-1].append(value_699)
                value_700 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_687, value_689, value_697, value_698, value_699)
                _stmt_stack[-1].append(value_700)
                value_701 = _Cell(value_700)
                _stmt_stack[-1].append(value_701)
                value_702 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_676, value_701)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_cb7ffd156d.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eb4e9671e8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eb4e9671e8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eb4e9671e8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb4e9671e8, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb4e9671e8:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb4e9671e8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_bf2aad49b3.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d0c3e7a32e = False
def fn____npm_cache_packages_e149b34141797f1bdf_d0c3e7a32e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d0c3e7a32e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0c3e7a32e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0c3e7a32e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0c3e7a32e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("uuid4")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("base64url")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("currencyCode")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("_null")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("sha1_hex")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("sha384_hex")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("sha384_base64")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
