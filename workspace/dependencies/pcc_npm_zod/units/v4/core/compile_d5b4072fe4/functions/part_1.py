# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_81584b6170 = False
def fn____npm_cache_packages_e149b34141797f1bdf_81584b6170(state, local_t2p_l372_e9c71ca793_0, local_t2p_l373_fd1ef3ff75_1, local_t2p_l374_9ec5c4477e_2, local_t2p_l375_d66d67585e_3, local_t2p_l376_fb16f85676_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_81584b6170"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_81584b6170, unit_232313f05355, unit_2fd2b32da27f, unit_51fda80c043a, unit_8bbb157562b1, unit_932fa0dc201b, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_81584b6170:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_81584b6170 = True
    with state._heap.frame(state, (local_t2p_l372_e9c71ca793_0, local_t2p_l373_fd1ef3ff75_1, local_t2p_l374_9ec5c4477e_2, local_t2p_l375_d66d67585e_3, local_t2p_l376_fb16f85676_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l376_fb16f85676_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = "bigint"
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_11, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = ""
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l376_fb16f85676_4.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = "n"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_22, value_31)
                        _stmt_stack[-1].append(value_32)
                        raise _Return(value_32)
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
                else:
                    pass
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
                value_33 = local_t2p_l376_fb16f85676_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_34)
                value_36 = value_35
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = "number"
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_38, value_41)
                value_43 = value_42
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_45)
                if value_46:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_47 = _Cell("Number")
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(True)
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_47, value_48)
                                _stmt_stack[-1].append(value_49)
                                local_t2p_l377_3c3776ac74_49 = value_49
                                _roots.scopes[-1].append(local_t2p_l377_3c3776ac74_49)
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
                                value_51 = local_t2p_l377_3c3776ac74_49
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = "isNaN"
                                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_52, value_55)
                                _stmt_stack[-1].append(value_56)
                                local_t2p_l378_4cbf8bf8ea_56 = value_56
                                _roots.scopes[-1].append(local_t2p_l378_4cbf8bf8ea_56)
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
                                value_58 = local_t2p_l377_3c3776ac74_49
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = local_t2p_l378_4cbf8bf8ea_56
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_59, value_61)
                                _stmt_stack[-1].append(value_62)
                                local_t2p_l379_bc5cb47596_62 = value_62
                                _roots.scopes[-1].append(local_t2p_l379_bc5cb47596_62)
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
                            value_64 = local_t2p_l379_bc5cb47596_62
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l377_3c3776ac74_49
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l378_4cbf8bf8ea_56
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            with _roots.heap.scope_context:
                                try:
                                    value_70 = local_t2p_l376_fb16f85676_4.get()
                                    value_71 = _Cell(value_70)
                                    value_72 = _Vector([value_71], 1)
                                    local_t2p_l380_2a14d53fa9_72 = _roots.bind(_Cell(value_72))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_74 = _roots.keep(local_t2p_l380_2a14d53fa9_72)
                                value_75 = value_74
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_65, value_67, value_69, value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = value_77
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_79)
                        if value_80:
                            _stmt_stack.append([])
                            try:
                                value_81 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb.get()
                                _stmt_stack[-1].append(value_81)
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell("ZodCompileUnsupportedError")
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_82, value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                with _roots.heap.scope_context:
                                    try:
                                        value_86 = "comparison check with NaN bound"
                                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                                        value_88 = _Cell(value_87)
                                        value_89 = _Vector([value_88], 1)
                                        local_t2p_l381_1f63369ed3_89 = _roots.bind(_Cell(value_89))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_91 = _roots.keep(local_t2p_l381_1f63369ed3_89)
                                    value_92 = value_91
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_85, value_93)
                                _stmt_stack[-1].append(value_94)
                                raise _Thrown("_exception_e18b50ad06c684", value_94, True)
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
                        else:
                            pass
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
                        value_95 = ""
                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = local_t2p_l376_fb16f85676_4.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = ""
                        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_101, value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_97, value_106)
                        _stmt_stack[-1].append(value_107)
                        raise _Return(value_107)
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
                else:
                    pass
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
                value_108 = local_t2p_l376_fb16f85676_4.get()
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell("Date")
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(True)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_110, value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_109, value_113)
                value_115 = value_114
                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_115,))
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_117)
                if value_118:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_119 = _Cell("Number")
                                _stmt_stack[-1].append(value_119)
                                value_120 = _Cell(True)
                                _stmt_stack[-1].append(value_120)
                                value_121 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_119, value_120)
                                _stmt_stack[-1].append(value_121)
                                local_t2p_l382_eec980ca0d_121 = value_121
                                _roots.scopes[-1].append(local_t2p_l382_eec980ca0d_121)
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
                                value_123 = local_t2p_l382_eec980ca0d_121
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = "isNaN"
                                value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
                                _stmt_stack[-1].append(value_126)
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_124, value_127)
                                _stmt_stack[-1].append(value_128)
                                local_t2p_l383_c3ad26a57c_128 = value_128
                                _roots.scopes[-1].append(local_t2p_l383_c3ad26a57c_128)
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
                                value_130 = local_t2p_l382_eec980ca0d_121
                                value_131 = _Cell(value_130)
                                _stmt_stack[-1].append(value_131)
                                value_132 = local_t2p_l383_c3ad26a57c_128
                                value_133 = _Cell(value_132)
                                _stmt_stack[-1].append(value_133)
                                value_134 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_131, value_133)
                                _stmt_stack[-1].append(value_134)
                                local_t2p_l384_0b8bfe78f7_134 = value_134
                                _roots.scopes[-1].append(local_t2p_l384_0b8bfe78f7_134)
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
                            value_136 = local_t2p_l384_0b8bfe78f7_134
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = local_t2p_l382_eec980ca0d_121
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = local_t2p_l383_c3ad26a57c_128
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_142 = local_t2p_l376_fb16f85676_4.get()
                                            local_t2p_l385_56d5c46ce1_142 = value_142
                                            _roots.scopes[-1].append(local_t2p_l385_56d5c46ce1_142)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_144 = local_t2p_l385_56d5c46ce1_142
                                            value_145 = _Cell(value_144)
                                            _stmt_stack[-1].append(value_145)
                                            value_146 = "getTime"
                                            value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
                                            _stmt_stack[-1].append(value_147)
                                            value_148 = _Cell(value_147)
                                            _stmt_stack[-1].append(value_148)
                                            value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_145, value_148)
                                            _stmt_stack[-1].append(value_149)
                                            local_t2p_l386_24bcf44e94_149 = value_149
                                            _roots.scopes[-1].append(local_t2p_l386_24bcf44e94_149)
                                        with _roots.heap.statement_context:
                                            value_151 = local_t2p_l385_56d5c46ce1_142
                                            value_152 = _Cell(value_151)
                                            _stmt_stack[-1].append(value_152)
                                            value_153 = local_t2p_l386_24bcf44e94_149
                                            value_154 = _Cell(value_153)
                                            _stmt_stack[-1].append(value_154)
                                            value_155 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_152, value_154)
                                            _stmt_stack[-1].append(value_155)
                                            local_t2p_l387_4172b1a838_155 = value_155
                                            _roots.scopes[-1].append(local_t2p_l387_4172b1a838_155)
                                        value_157 = local_t2p_l387_4172b1a838_155
                                        value_158 = _Cell(value_157)
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = local_t2p_l385_56d5c46ce1_142
                                        value_160 = _Cell(value_159)
                                        _stmt_stack[-1].append(value_160)
                                        value_161 = local_t2p_l386_24bcf44e94_149
                                        value_162 = _Cell(value_161)
                                        _stmt_stack[-1].append(value_162)
                                        def value_163():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_164 = _Vector([], 0)
                                                    local_t2p_l388_6f31287587_164 = _roots.bind(_Cell(value_164))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_166 = _roots.keep(local_t2p_l388_6f31287587_164)
                                                value_167 = value_166
                                            return value_167
                                        value_168 = _roots.keep(value_163())
                                        value_169 = _Cell(value_168)
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_158, value_160, value_162, value_169)
                                        _stmt_stack[-1].append(value_170)
                                        value_171 = value_170
                                    value_172 = _Cell(value_171)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = _roots.keep(_Vector([value_172], 1))
                                    local_t2p_l389_3da7494dc8_173 = _roots.bind(_Cell(value_173))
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
                                value_175 = _roots.keep(local_t2p_l389_3da7494dc8_173)
                                value_176 = value_175
                            value_177 = _Cell(value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_137, value_139, value_141, value_177)
                            _stmt_stack[-1].append(value_178)
                            value_179 = value_178
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_180)
                        if value_181:
                            _stmt_stack.append([])
                            try:
                                value_182 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb.get()
                                _stmt_stack[-1].append(value_182)
                                value_183 = _Cell(value_182)
                                _stmt_stack[-1].append(value_183)
                                value_184 = _Cell("ZodCompileUnsupportedError")
                                _stmt_stack[-1].append(value_184)
                                value_185 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_183, value_184)
                                _stmt_stack[-1].append(value_185)
                                value_186 = _Cell(value_185)
                                _stmt_stack[-1].append(value_186)
                                with _roots.heap.scope_context:
                                    try:
                                        value_187 = "comparison check with Invalid Date bound"
                                        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_187,))
                                        value_189 = _Cell(value_188)
                                        value_190 = _Vector([value_189], 1)
                                        local_t2p_l390_a7b6cdc305_190 = _roots.bind(_Cell(value_190))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_192 = _roots.keep(local_t2p_l390_a7b6cdc305_190)
                                    value_193 = value_192
                                value_194 = _Cell(value_193)
                                _stmt_stack[-1].append(value_194)
                                value_195 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_186, value_194)
                                _stmt_stack[-1].append(value_195)
                                raise _Thrown("_exception_e18b50ad06c684", value_195, True)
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
                        else:
                            pass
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
                        value_196 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185")
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell("addConstant")
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(2.0)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell("function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}")
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell(True)
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell(True)
                        _stmt_stack[-1].append(value_201)
                        def value_202():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_202()
                            return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                        value_203 = _roots.keep(value_202())
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_196, value_197, value_198, value_199, value_200, value_201, value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_207)
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        with _roots.heap.scope_context:
                            try:
                                value_209 = local_t2p_l375_d66d67585e_3.get()
                                value_210 = _Cell(value_209)
                                value_211 = local_t2p_l376_fb16f85676_4.get()
                                value_212 = _Cell(value_211)
                                value_213 = _Vector([value_210, value_212], 2)
                                local_t2p_l391_0a6d4143c5_213 = _roots.bind(_Cell(value_213))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_215 = _roots.keep(local_t2p_l391_0a6d4143c5_213)
                            value_216 = value_215
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell("addConstant")
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell(True)
                        _stmt_stack[-1].append(value_219)
                        value_220 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_206, value_208, value_217, value_218, value_219)
                        _stmt_stack[-1].append(value_220)
                        raise _Return(value_220)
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
                else:
                    pass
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
                value_221 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb.get()
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = _Cell("ZodCompileUnsupportedError")
                _stmt_stack[-1].append(value_223)
                value_224 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_222, value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_226 = "comparison check bound of type "
                        value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
                        _stmt_stack[-1].append(value_227)
                        value_228 = _Cell(value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = local_t2p_l376_fb16f85676_4.get()
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_230)
                        value_232 = value_231
                        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_232,))
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell(value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_234)
                        _stmt_stack[-1].append(value_235)
                        value_236 = _Cell(value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = ""
                        value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_237,))
                        _stmt_stack[-1].append(value_238)
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_236, value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = _Cell(value_240)
                        _stmt_stack[-1].append(value_241)
                        value_242 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_228, value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = _Cell(value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = _roots.keep(_Vector([value_243], 1))
                        local_t2p_l392_0156687b58_244 = _roots.bind(_Cell(value_244))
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
                    value_246 = _roots.keep(local_t2p_l392_0156687b58_244)
                    value_247 = value_246
                value_248 = _Cell(value_247)
                _stmt_stack[-1].append(value_248)
                value_249 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_225, value_248)
                _stmt_stack[-1].append(value_249)
                raise _Thrown("_exception_e18b50ad06c684", value_249, True)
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
                value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_250)
                raise _Return(value_250)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ec02cfde9b = False
def fn____npm_cache_packages_e149b34141797f1bdf_ec02cfde9b(state, local_t2p_l1317_65ba9e4b78_0, local_t2p_l1318_7602cd944c_1, local_t2p_l1319_8e6c12d567_2, local_t2p_l1320_0e63055124_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ec02cfde9b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec02cfde9b, unit_232313f05355, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec02cfde9b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec02cfde9b = True
    with state._heap.frame(state, (local_t2p_l1317_65ba9e4b78_0, local_t2p_l1318_7602cd944c_1, local_t2p_l1319_8e6c12d567_2, local_t2p_l1320_0e63055124_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l1320_0e63055124_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("_zod")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("optin")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "optional"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_12, value_15)
                        value_17 = value_16
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l1321_25514f801d_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l1321_25514f801d_18)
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
                    value_20 = local_t2p_l1321_25514f801d_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_21)
                    if value_22:
                        value_24 = local_t2p_l1320_0e63055124_3.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("_zod")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("optout")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_28, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = "optional"
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_31, value_34)
                        value_36 = value_35
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        value_23 = value_37
                    else:
                        value_38 = local_t2p_l1321_25514f801d_18
                        value_23 = value_38
                    value_39 = _roots.keep(value_23)
                _roots.operands[0].append(value_39)
                return value_39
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
            try:
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_40)
                return value_40
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9e7f96f514 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9e7f96f514(state, local_t2p_l1329_27b9b079a7_0, local_t2p_l1330_c9453930cf_1, local_t2p_l1331_4485f46601_2, local_t2p_l1332_d3a753b02b_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9e7f96f514"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e7f96f514, unit_232313f05355, unit_71e806ae5b9b, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e7f96f514:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_4 as unit_71e806ae5b9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e7f96f514 = True
    with state._heap.frame(state, (local_t2p_l1329_27b9b079a7_0, local_t2p_l1330_c9453930cf_1, local_t2p_l1331_4485f46601_2, local_t2p_l1332_d3a753b02b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("def")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1333_9295fcca58_7 = _roots.bind(_Cell(value_7))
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
                value_9 = local_t2p_l1333_9295fcca58_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1332_d3a753b02b_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("_zod")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("def")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_18)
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l1333_9295fcca58_7.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("type")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l1334_c303ee934b_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l1334_c303ee934b_25)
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
                    try:
                        local_t2p_l1335_3202cb875a_26 = 28
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_28 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l1335_3202cb875a_26
                                    value_31 = value_30 == 28
                                    value_32 = value_31
                                    if value_31:
                                        value_33 = local_t2p_l1334_c303ee934b_25
                                        value_34 = "string"
                                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = _storage._equal_e18b50ad06c684(value_33, value_35)
                                        value_32 = value_36
                                    if value_32:
                                        def value_37():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_37()
                                    else:
                                        pass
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
                                    value_38 = local_t2p_l1335_3202cb875a_26
                                    value_39 = value_38 == 28
                                    value_40 = value_39
                                    if value_39:
                                        value_41 = local_t2p_l1334_c303ee934b_25
                                        value_42 = "number"
                                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _storage._equal_e18b50ad06c684(value_41, value_43)
                                        value_40 = value_44
                                    if value_40:
                                        def value_45():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 1
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_45()
                                    else:
                                        pass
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
                                    value_46 = local_t2p_l1335_3202cb875a_26
                                    value_47 = value_46 == 28
                                    value_48 = value_47
                                    if value_47:
                                        value_49 = local_t2p_l1334_c303ee934b_25
                                        value_50 = "boolean"
                                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = _storage._equal_e18b50ad06c684(value_49, value_51)
                                        value_48 = value_52
                                    if value_48:
                                        def value_53():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 2
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_53()
                                    else:
                                        pass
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
                                    value_54 = local_t2p_l1335_3202cb875a_26
                                    value_55 = value_54 == 28
                                    value_56 = value_55
                                    if value_55:
                                        value_57 = local_t2p_l1334_c303ee934b_25
                                        value_58 = "bigint"
                                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = _storage._equal_e18b50ad06c684(value_57, value_59)
                                        value_56 = value_60
                                    if value_56:
                                        def value_61():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 3
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_61()
                                    else:
                                        pass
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
                                    value_62 = local_t2p_l1335_3202cb875a_26
                                    value_63 = value_62 == 28
                                    value_64 = value_63
                                    if value_63:
                                        value_65 = local_t2p_l1334_c303ee934b_25
                                        value_66 = "symbol"
                                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = _storage._equal_e18b50ad06c684(value_65, value_67)
                                        value_64 = value_68
                                    if value_64:
                                        def value_69():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 4
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_69()
                                    else:
                                        pass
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
                                    value_70 = local_t2p_l1335_3202cb875a_26
                                    value_71 = value_70 == 28
                                    value_72 = value_71
                                    if value_71:
                                        value_73 = local_t2p_l1334_c303ee934b_25
                                        value_74 = "null"
                                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = _storage._equal_e18b50ad06c684(value_73, value_75)
                                        value_72 = value_76
                                    if value_72:
                                        def value_77():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 5
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_77()
                                    else:
                                        pass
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
                                    value_78 = local_t2p_l1335_3202cb875a_26
                                    value_79 = value_78 == 28
                                    value_80 = value_79
                                    if value_79:
                                        value_81 = local_t2p_l1334_c303ee934b_25
                                        value_82 = "nan"
                                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = _storage._equal_e18b50ad06c684(value_81, value_83)
                                        value_80 = value_84
                                    if value_80:
                                        def value_85():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 6
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_85()
                                    else:
                                        pass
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
                                    value_86 = local_t2p_l1335_3202cb875a_26
                                    value_87 = value_86 == 28
                                    value_88 = value_87
                                    if value_87:
                                        value_89 = local_t2p_l1334_c303ee934b_25
                                        value_90 = "date"
                                        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = _storage._equal_e18b50ad06c684(value_89, value_91)
                                        value_88 = value_92
                                    if value_88:
                                        def value_93():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 7
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_93()
                                    else:
                                        pass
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
                                    value_94 = local_t2p_l1335_3202cb875a_26
                                    value_95 = value_94 == 28
                                    value_96 = value_95
                                    if value_95:
                                        value_97 = local_t2p_l1334_c303ee934b_25
                                        value_98 = "object"
                                        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = _storage._equal_e18b50ad06c684(value_97, value_99)
                                        value_96 = value_100
                                    if value_96:
                                        def value_101():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 8
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_101()
                                    else:
                                        pass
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
                                    value_102 = local_t2p_l1335_3202cb875a_26
                                    value_103 = value_102 == 28
                                    value_104 = value_103
                                    if value_103:
                                        value_105 = local_t2p_l1334_c303ee934b_25
                                        value_106 = "array"
                                        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = _storage._equal_e18b50ad06c684(value_105, value_107)
                                        value_104 = value_108
                                    if value_104:
                                        def value_109():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 9
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_109()
                                    else:
                                        pass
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
                                    value_110 = local_t2p_l1335_3202cb875a_26
                                    value_111 = value_110 == 28
                                    value_112 = value_111
                                    if value_111:
                                        value_113 = local_t2p_l1334_c303ee934b_25
                                        value_114 = "tuple"
                                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = _storage._equal_e18b50ad06c684(value_113, value_115)
                                        value_112 = value_116
                                    if value_112:
                                        def value_117():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 10
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_117()
                                    else:
                                        pass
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
                                    value_118 = local_t2p_l1335_3202cb875a_26
                                    value_119 = value_118 == 28
                                    value_120 = value_119
                                    if value_119:
                                        value_121 = local_t2p_l1334_c303ee934b_25
                                        value_122 = "record"
                                        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = _storage._equal_e18b50ad06c684(value_121, value_123)
                                        value_120 = value_124
                                    if value_120:
                                        def value_125():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 11
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_125()
                                    else:
                                        pass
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
                                    value_126 = local_t2p_l1335_3202cb875a_26
                                    value_127 = value_126 == 28
                                    value_128 = value_127
                                    if value_127:
                                        value_129 = local_t2p_l1334_c303ee934b_25
                                        value_130 = "map"
                                        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = _storage._equal_e18b50ad06c684(value_129, value_131)
                                        value_128 = value_132
                                    if value_128:
                                        def value_133():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 12
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_133()
                                    else:
                                        pass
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
                                    value_134 = local_t2p_l1335_3202cb875a_26
                                    value_135 = value_134 == 28
                                    value_136 = value_135
                                    if value_135:
                                        value_137 = local_t2p_l1334_c303ee934b_25
                                        value_138 = "set"
                                        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = _storage._equal_e18b50ad06c684(value_137, value_139)
                                        value_136 = value_140
                                    if value_136:
                                        def value_141():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 13
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_141()
                                    else:
                                        pass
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
                                    value_142 = local_t2p_l1335_3202cb875a_26
                                    value_143 = value_142 == 28
                                    value_144 = value_143
                                    if value_143:
                                        value_145 = local_t2p_l1334_c303ee934b_25
                                        value_146 = "file"
                                        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = _storage._equal_e18b50ad06c684(value_145, value_147)
                                        value_144 = value_148
                                    if value_144:
                                        def value_149():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 14
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_149()
                                    else:
                                        pass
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
                                    value_150 = local_t2p_l1335_3202cb875a_26
                                    value_151 = value_150 == 28
                                    value_152 = value_151
                                    if value_151:
                                        value_153 = local_t2p_l1334_c303ee934b_25
                                        value_154 = "template_literal"
                                        value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_154,))
                                        _stmt_stack[-1].append(value_155)
                                        value_156 = _storage._equal_e18b50ad06c684(value_153, value_155)
                                        value_152 = value_156
                                    if value_152:
                                        def value_157():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 15
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_157()
                                    else:
                                        pass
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
                                    value_158 = local_t2p_l1335_3202cb875a_26
                                    value_159 = value_158 == 28
                                    value_160 = value_159
                                    if value_159:
                                        value_161 = local_t2p_l1334_c303ee934b_25
                                        value_162 = "never"
                                        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
                                        _stmt_stack[-1].append(value_163)
                                        value_164 = _storage._equal_e18b50ad06c684(value_161, value_163)
                                        value_160 = value_164
                                    if value_160:
                                        def value_165():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 16
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_165()
                                    else:
                                        pass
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
                                    value_166 = local_t2p_l1335_3202cb875a_26
                                    value_167 = value_166 == 28
                                    value_168 = value_167
                                    if value_167:
                                        value_169 = local_t2p_l1334_c303ee934b_25
                                        value_170 = "success"
                                        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_170,))
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = _storage._equal_e18b50ad06c684(value_169, value_171)
                                        value_168 = value_172
                                    if value_168:
                                        def value_173():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 17
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_173()
                                    else:
                                        pass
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
                                    value_174 = local_t2p_l1335_3202cb875a_26
                                    value_175 = value_174 == 28
                                    value_176 = value_175
                                    if value_175:
                                        value_177 = local_t2p_l1334_c303ee934b_25
                                        value_178 = "literal"
                                        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = _storage._equal_e18b50ad06c684(value_177, value_179)
                                        value_176 = value_180
                                    if value_176:
                                        def value_181():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 18
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_181()
                                    else:
                                        pass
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
                                    value_182 = local_t2p_l1335_3202cb875a_26
                                    value_183 = value_182 == 28
                                    value_184 = value_183
                                    if value_183:
                                        value_185 = local_t2p_l1334_c303ee934b_25
                                        value_186 = "enum"
                                        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
                                        _stmt_stack[-1].append(value_187)
                                        value_188 = _storage._equal_e18b50ad06c684(value_185, value_187)
                                        value_184 = value_188
                                    if value_184:
                                        def value_189():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 19
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_189()
                                    else:
                                        pass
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
                                    value_190 = local_t2p_l1335_3202cb875a_26
                                    value_191 = value_190 == 28
                                    value_192 = value_191
                                    if value_191:
                                        value_193 = local_t2p_l1334_c303ee934b_25
                                        value_194 = "optional"
                                        value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_194,))
                                        _stmt_stack[-1].append(value_195)
                                        value_196 = _storage._equal_e18b50ad06c684(value_193, value_195)
                                        value_192 = value_196
                                    if value_192:
                                        def value_197():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 20
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_197()
                                    else:
                                        pass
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
                                    value_198 = local_t2p_l1335_3202cb875a_26
                                    value_199 = value_198 == 28
                                    value_200 = value_199
                                    if value_199:
                                        value_201 = local_t2p_l1334_c303ee934b_25
                                        value_202 = "nullable"
                                        value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_202,))
                                        _stmt_stack[-1].append(value_203)
                                        value_204 = _storage._equal_e18b50ad06c684(value_201, value_203)
                                        value_200 = value_204
                                    if value_200:
                                        def value_205():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 21
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_205()
                                    else:
                                        pass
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
                                    value_206 = local_t2p_l1335_3202cb875a_26
                                    value_207 = value_206 == 28
                                    value_208 = value_207
                                    if value_207:
                                        value_209 = local_t2p_l1334_c303ee934b_25
                                        value_210 = "readonly"
                                        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_210,))
                                        _stmt_stack[-1].append(value_211)
                                        value_212 = _storage._equal_e18b50ad06c684(value_209, value_211)
                                        value_208 = value_212
                                    if value_208:
                                        def value_213():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 22
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_213()
                                    else:
                                        pass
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
                                    value_214 = local_t2p_l1335_3202cb875a_26
                                    value_215 = value_214 == 28
                                    value_216 = value_215
                                    if value_215:
                                        value_217 = local_t2p_l1334_c303ee934b_25
                                        value_218 = "nonoptional"
                                        value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_218,))
                                        _stmt_stack[-1].append(value_219)
                                        value_220 = _storage._equal_e18b50ad06c684(value_217, value_219)
                                        value_216 = value_220
                                    if value_216:
                                        def value_221():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 23
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_221()
                                    else:
                                        pass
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
                                    value_222 = local_t2p_l1335_3202cb875a_26
                                    value_223 = value_222 == 28
                                    value_224 = value_223
                                    if value_223:
                                        value_225 = local_t2p_l1334_c303ee934b_25
                                        value_226 = "union"
                                        value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = _storage._equal_e18b50ad06c684(value_225, value_227)
                                        value_224 = value_228
                                    if value_224:
                                        def value_229():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 24
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_229()
                                    else:
                                        pass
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
                                    value_230 = local_t2p_l1335_3202cb875a_26
                                    value_231 = value_230 == 28
                                    value_232 = value_231
                                    if value_231:
                                        value_233 = local_t2p_l1334_c303ee934b_25
                                        value_234 = "intersection"
                                        value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_234,))
                                        _stmt_stack[-1].append(value_235)
                                        value_236 = _storage._equal_e18b50ad06c684(value_233, value_235)
                                        value_232 = value_236
                                    if value_232:
                                        def value_237():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 25
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_237()
                                    else:
                                        pass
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
                                    value_238 = local_t2p_l1335_3202cb875a_26
                                    value_239 = value_238 == 28
                                    value_240 = value_239
                                    if value_239:
                                        value_241 = local_t2p_l1334_c303ee934b_25
                                        value_242 = "pipe"
                                        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_242,))
                                        _stmt_stack[-1].append(value_243)
                                        value_244 = _storage._equal_e18b50ad06c684(value_241, value_243)
                                        value_240 = value_244
                                    if value_240:
                                        def value_245():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 26
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_245()
                                    else:
                                        pass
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
                                    value_246 = local_t2p_l1335_3202cb875a_26
                                    value_247 = value_246 == 28
                                    if value_247:
                                        def value_248():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            try:
                                                local_t2p_l1335_3202cb875a_26 = 27
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_248()
                                    else:
                                        pass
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
                                    value_249 = local_t2p_l1335_3202cb875a_26
                                    value_250 = value_249 <= 0
                                    if value_250:
                                        pass
                                    else:
                                        pass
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
                                    value_251 = local_t2p_l1335_3202cb875a_26
                                    value_252 = value_251 <= 1
                                    if value_252:
                                        pass
                                    else:
                                        pass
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
                                    value_253 = local_t2p_l1335_3202cb875a_26
                                    value_254 = value_253 <= 2
                                    if value_254:
                                        pass
                                    else:
                                        pass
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
                                    value_255 = local_t2p_l1335_3202cb875a_26
                                    value_256 = value_255 <= 3
                                    if value_256:
                                        pass
                                    else:
                                        pass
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
                                    value_257 = local_t2p_l1335_3202cb875a_26
                                    value_258 = value_257 <= 4
                                    if value_258:
                                        pass
                                    else:
                                        pass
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
                                    value_259 = local_t2p_l1335_3202cb875a_26
                                    value_260 = value_259 <= 5
                                    if value_260:
                                        pass
                                    else:
                                        pass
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
                                    value_261 = local_t2p_l1335_3202cb875a_26
                                    value_262 = value_261 <= 6
                                    if value_262:
                                        pass
                                    else:
                                        pass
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
                                    value_263 = local_t2p_l1335_3202cb875a_26
                                    value_264 = value_263 <= 7
                                    if value_264:
                                        pass
                                    else:
                                        pass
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
                                    value_265 = local_t2p_l1335_3202cb875a_26
                                    value_266 = value_265 <= 8
                                    if value_266:
                                        pass
                                    else:
                                        pass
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
                                    value_267 = local_t2p_l1335_3202cb875a_26
                                    value_268 = value_267 <= 9
                                    if value_268:
                                        pass
                                    else:
                                        pass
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
                                    value_269 = local_t2p_l1335_3202cb875a_26
                                    value_270 = value_269 <= 10
                                    if value_270:
                                        pass
                                    else:
                                        pass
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
                                    value_271 = local_t2p_l1335_3202cb875a_26
                                    value_272 = value_271 <= 11
                                    if value_272:
                                        pass
                                    else:
                                        pass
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
                                    value_273 = local_t2p_l1335_3202cb875a_26
                                    value_274 = value_273 <= 12
                                    if value_274:
                                        pass
                                    else:
                                        pass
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
                                    value_275 = local_t2p_l1335_3202cb875a_26
                                    value_276 = value_275 <= 13
                                    if value_276:
                                        pass
                                    else:
                                        pass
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
                                    value_277 = local_t2p_l1335_3202cb875a_26
                                    value_278 = value_277 <= 14
                                    if value_278:
                                        pass
                                    else:
                                        pass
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
                                    value_279 = local_t2p_l1335_3202cb875a_26
                                    value_280 = value_279 <= 15
                                    if value_280:
                                        pass
                                    else:
                                        pass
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
                                    value_281 = local_t2p_l1335_3202cb875a_26
                                    value_282 = value_281 <= 16
                                    if value_282:
                                        pass
                                    else:
                                        pass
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
                                    value_283 = local_t2p_l1335_3202cb875a_26
                                    value_284 = value_283 <= 17
                                    if value_284:
                                        def value_285():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            _stmt_stack.append([])
                                            try:
                                                value_286 = False
                                                value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_286,))
                                                _stmt_stack[-1].append(value_287)
                                                raise _Return(value_287)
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
                                        value_285()
                                    else:
                                        pass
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
                                with _roots.heap.statement_context:
                                    value_288 = local_t2p_l1335_3202cb875a_26
                                    value_289 = value_288 <= 18
                                    if value_289:
                                        def value_290():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_291 = local_t2p_l1333_9295fcca58_7.get()
                                                        _stmt_stack[-1].append(value_291)
                                                        value_292 = _Cell(value_291)
                                                        _stmt_stack[-1].append(value_292)
                                                        value_293 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_292)
                                                        _stmt_stack[-1].append(value_293)
                                                        value_294 = _Cell(value_293)
                                                        _stmt_stack[-1].append(value_294)
                                                        value_295 = _Cell("values")
                                                        _stmt_stack[-1].append(value_295)
                                                        value_296 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_294, value_295)
                                                        _stmt_stack[-1].append(value_296)
                                                        local_t2p_l1336_2c2947d66e_296 = value_296
                                                        _roots.scopes[-1].append(local_t2p_l1336_2c2947d66e_296)
                                                    value_298 = local_t2p_l1336_2c2947d66e_296
                                                    value_299 = value_298.tag
                                                    value_300 = value_299 == 0
                                                    value_301 = value_300
                                                    if not value_300:
                                                        value_302 = local_t2p_l1336_2c2947d66e_296
                                                        value_303 = value_302.tag
                                                        value_304 = value_303 == 1
                                                        value_301 = value_304
                                                    if value_301:
                                                        value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_306)
                                                        value_305 = value_306
                                                    else:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_307 = local_t2p_l1336_2c2947d66e_296
                                                                local_t2p_l1337_2c99b6794c_307 = value_307
                                                                _roots.scopes[-1].append(local_t2p_l1337_2c99b6794c_307)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_309 = local_t2p_l1337_2c99b6794c_307
                                                                value_310 = _Cell(value_309)
                                                                _stmt_stack[-1].append(value_310)
                                                                value_311 = "includes"
                                                                value_312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_311,))
                                                                _stmt_stack[-1].append(value_312)
                                                                value_313 = _Cell(value_312)
                                                                _stmt_stack[-1].append(value_313)
                                                                value_314 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_310, value_313)
                                                                _stmt_stack[-1].append(value_314)
                                                                local_t2p_l1338_7ba322e636_314 = value_314
                                                                _roots.scopes[-1].append(local_t2p_l1338_7ba322e636_314)
                                                            with _roots.heap.statement_context:
                                                                value_316 = local_t2p_l1337_2c99b6794c_307
                                                                value_317 = _Cell(value_316)
                                                                _stmt_stack[-1].append(value_317)
                                                                value_318 = local_t2p_l1338_7ba322e636_314
                                                                value_319 = _Cell(value_318)
                                                                _stmt_stack[-1].append(value_319)
                                                                value_320 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_317, value_319)
                                                                _stmt_stack[-1].append(value_320)
                                                                local_t2p_l1339_d829d05837_320 = value_320
                                                                _roots.scopes[-1].append(local_t2p_l1339_d829d05837_320)
                                                            value_322 = local_t2p_l1339_d829d05837_320
                                                            value_323 = _Cell(value_322)
                                                            _stmt_stack[-1].append(value_323)
                                                            value_324 = local_t2p_l1337_2c99b6794c_307
                                                            value_325 = _Cell(value_324)
                                                            _stmt_stack[-1].append(value_325)
                                                            value_326 = local_t2p_l1338_7ba322e636_314
                                                            value_327 = _Cell(value_326)
                                                            _stmt_stack[-1].append(value_327)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_328 = _Cell("undefined")
                                                                    _stmt_stack[-1].append(value_328)
                                                                    value_329 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_329)
                                                                    value_330 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_328, value_329)
                                                                    _stmt_stack[-1].append(value_330)
                                                                    value_331 = _Cell(value_330)
                                                                    _stmt_stack[-1].append(value_331)
                                                                    value_332 = _roots.keep(_Vector([value_331], 1))
                                                                    local_t2p_l1340_856eb1152f_332 = _roots.bind(_Cell(value_332))
                                                                value_334 = _roots.keep(local_t2p_l1340_856eb1152f_332)
                                                                value_335 = value_334
                                                            value_336 = _Cell(value_335)
                                                            _stmt_stack[-1].append(value_336)
                                                            value_337 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_323, value_325, value_327, value_336)
                                                            _stmt_stack[-1].append(value_337)
                                                            value_338 = value_337
                                                        value_305 = value_338
                                                    value_339 = _roots.keep(value_305)
                                                value_340 = _Cell(value_339)
                                                _stmt_stack[-1].append(value_340)
                                                value_341 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_340)
                                                value_342 = not (value_341)
                                                value_343 = value_342
                                                value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_343,))
                                                _stmt_stack[-1].append(value_344)
                                                value_345 = _Cell(value_344)
                                                _stmt_stack[-1].append(value_345)
                                                value_346 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_345)
                                                value_347 = not (value_346)
                                                value_348 = value_347
                                                value_349 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_348,))
                                                _stmt_stack[-1].append(value_349)
                                                raise _Return(value_349)
                                        value_290()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_350 = local_t2p_l1335_3202cb875a_26
                                    value_351 = value_350 <= 19
                                    if value_351:
                                        def value_352():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_353 = local_t2p_l1332_d3a753b02b_3.get()
                                                        _stmt_stack[-1].append(value_353)
                                                        value_354 = _Cell(value_353)
                                                        _stmt_stack[-1].append(value_354)
                                                        value_355 = _Cell("_zod")
                                                        _stmt_stack[-1].append(value_355)
                                                        value_356 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_354, value_355)
                                                        _stmt_stack[-1].append(value_356)
                                                        value_357 = _Cell(value_356)
                                                        _stmt_stack[-1].append(value_357)
                                                        value_358 = _Cell("values")
                                                        _stmt_stack[-1].append(value_358)
                                                        value_359 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_357, value_358)
                                                        _stmt_stack[-1].append(value_359)
                                                        local_t2p_l1341_bd7abc058d_359 = value_359
                                                        _roots.scopes[-1].append(local_t2p_l1341_bd7abc058d_359)
                                                    value_361 = local_t2p_l1341_bd7abc058d_359
                                                    value_362 = value_361.tag
                                                    value_363 = value_362 == 0
                                                    value_364 = value_363
                                                    if not value_363:
                                                        value_365 = local_t2p_l1341_bd7abc058d_359
                                                        value_366 = value_365.tag
                                                        value_367 = value_366 == 1
                                                        value_364 = value_367
                                                    if value_364:
                                                        value_369 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_369)
                                                        value_368 = value_369
                                                    else:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_370 = local_t2p_l1341_bd7abc058d_359
                                                                local_t2p_l1342_ce08cb95c6_370 = value_370
                                                                _roots.scopes[-1].append(local_t2p_l1342_ce08cb95c6_370)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_372 = local_t2p_l1342_ce08cb95c6_370
                                                                value_373 = _Cell(value_372)
                                                                _stmt_stack[-1].append(value_373)
                                                                value_374 = "has"
                                                                value_375 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_374,))
                                                                _stmt_stack[-1].append(value_375)
                                                                value_376 = _Cell(value_375)
                                                                _stmt_stack[-1].append(value_376)
                                                                value_377 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_373, value_376)
                                                                _stmt_stack[-1].append(value_377)
                                                                local_t2p_l1343_5f626a2bcc_377 = value_377
                                                                _roots.scopes[-1].append(local_t2p_l1343_5f626a2bcc_377)
                                                            with _roots.heap.statement_context:
                                                                value_379 = local_t2p_l1342_ce08cb95c6_370
                                                                value_380 = _Cell(value_379)
                                                                _stmt_stack[-1].append(value_380)
                                                                value_381 = local_t2p_l1343_5f626a2bcc_377
                                                                value_382 = _Cell(value_381)
                                                                _stmt_stack[-1].append(value_382)
                                                                value_383 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_380, value_382)
                                                                _stmt_stack[-1].append(value_383)
                                                                local_t2p_l1344_a1f778db97_383 = value_383
                                                                _roots.scopes[-1].append(local_t2p_l1344_a1f778db97_383)
                                                            value_385 = local_t2p_l1344_a1f778db97_383
                                                            value_386 = _Cell(value_385)
                                                            _stmt_stack[-1].append(value_386)
                                                            value_387 = local_t2p_l1342_ce08cb95c6_370
                                                            value_388 = _Cell(value_387)
                                                            _stmt_stack[-1].append(value_388)
                                                            value_389 = local_t2p_l1343_5f626a2bcc_377
                                                            value_390 = _Cell(value_389)
                                                            _stmt_stack[-1].append(value_390)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_391 = _Cell("undefined")
                                                                    _stmt_stack[-1].append(value_391)
                                                                    value_392 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_392)
                                                                    value_393 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_391, value_392)
                                                                    _stmt_stack[-1].append(value_393)
                                                                    value_394 = _Cell(value_393)
                                                                    _stmt_stack[-1].append(value_394)
                                                                    value_395 = _roots.keep(_Vector([value_394], 1))
                                                                    local_t2p_l1345_5857ac74f1_395 = _roots.bind(_Cell(value_395))
                                                                value_397 = _roots.keep(local_t2p_l1345_5857ac74f1_395)
                                                                value_398 = value_397
                                                            value_399 = _Cell(value_398)
                                                            _stmt_stack[-1].append(value_399)
                                                            value_400 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_386, value_388, value_390, value_399)
                                                            _stmt_stack[-1].append(value_400)
                                                            value_401 = value_400
                                                        value_368 = value_401
                                                    value_402 = _roots.keep(value_368)
                                                value_403 = _Cell(value_402)
                                                _stmt_stack[-1].append(value_403)
                                                value_404 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_403)
                                                value_405 = not (value_404)
                                                value_406 = value_405
                                                value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_406,))
                                                _stmt_stack[-1].append(value_407)
                                                value_408 = _Cell(value_407)
                                                _stmt_stack[-1].append(value_408)
                                                value_409 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_408)
                                                value_410 = not (value_409)
                                                value_411 = value_410
                                                value_412 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_411,))
                                                _stmt_stack[-1].append(value_412)
                                                raise _Return(value_412)
                                        value_352()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_413 = local_t2p_l1335_3202cb875a_26
                                    value_414 = value_413 <= 20
                                    if value_414:
                                        def value_415():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            _stmt_stack.append([])
                                            try:
                                                value_416 = True
                                                value_417 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_416,))
                                                _stmt_stack[-1].append(value_417)
                                                raise _Return(value_417)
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
                                        value_415()
                                    else:
                                        pass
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
                                    value_418 = local_t2p_l1335_3202cb875a_26
                                    value_419 = value_418 <= 21
                                    if value_419:
                                        pass
                                    else:
                                        pass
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
                                    value_420 = local_t2p_l1335_3202cb875a_26
                                    value_421 = value_420 <= 22
                                    if value_421:
                                        pass
                                    else:
                                        pass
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
                                with _roots.heap.statement_context:
                                    value_422 = local_t2p_l1335_3202cb875a_26
                                    value_423 = value_422 <= 23
                                    if value_423:
                                        def value_424():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            with _roots.heap.statement_context:
                                                value_425 = local_t2p_l1333_9295fcca58_7.get()
                                                _stmt_stack[-1].append(value_425)
                                                value_426 = _Cell(value_425)
                                                _stmt_stack[-1].append(value_426)
                                                value_427 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_426)
                                                _stmt_stack[-1].append(value_427)
                                                value_428 = _Cell(value_427)
                                                _stmt_stack[-1].append(value_428)
                                                value_429 = _Cell("innerType")
                                                _stmt_stack[-1].append(value_429)
                                                value_430 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_428, value_429)
                                                _stmt_stack[-1].append(value_430)
                                                value_431 = _Cell(value_430)
                                                _stmt_stack[-1].append(value_431)
                                                value_432 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_431)
                                                if value_432:
                                                    value_434 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:55189")
                                                    _stmt_stack[-1].append(value_434)
                                                    value_435 = _Cell("mayOutputUndefined")
                                                    _stmt_stack[-1].append(value_435)
                                                    value_436 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_436)
                                                    value_437 = _Cell("function mayOutputUndefined(schema) {\n    const def = schema._zod.def;\n    switch (def.type) {\n        case \"string\":\n        case \"number\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"null\":\n        case \"nan\":\n        case \"date\":\n        case \"object\":\n        case \"array\":\n        case \"tuple\":\n        case \"record\":\n        case \"map\":\n        case \"set\":\n        case \"file\":\n        case \"template_literal\":\n        case \"never\":\n        case \"success\":\n            return false;\n        case \"literal\":\n            return !!def.values?.includes(undefined);\n        case \"enum\":\n            return !!schema._zod.values?.has(undefined);\n        case \"optional\":\n            return true;\n        case \"nullable\":\n        case \"readonly\":\n        case \"nonoptional\":\n            return def.innerType ? mayOutputUndefined(def.innerType) : true;\n        case \"union\":\n            return def.options ? def.options.some(mayOutputUndefined) : true;\n        case \"intersection\":\n            return !def.left || !def.right || mayOutputUndefined(def.left) || mayOutputUndefined(def.right);\n        case \"pipe\":\n            return def.out ? mayOutputUndefined(def.out) : true;\n        default:\n            // any/unknown/undefined/void/default/prefault/transform/custom/lazy/catch\n            return true;\n    }\n}")
                                                    _stmt_stack[-1].append(value_437)
                                                    value_438 = _Cell(True)
                                                    _stmt_stack[-1].append(value_438)
                                                    value_439 = _Cell(True)
                                                    _stmt_stack[-1].append(value_439)
                                                    def value_440():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_440()
                                                        return _Function(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86, invoke, clone, state._function_code(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86), (state, ))
                                                    value_441 = _roots.keep(value_440())
                                                    value_442 = _Cell(value_441)
                                                    _stmt_stack[-1].append(value_442)
                                                    value_443 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_434, value_435, value_436, value_437, value_438, value_439, value_442)
                                                    _stmt_stack[-1].append(value_443)
                                                    value_444 = _Cell(value_443)
                                                    _stmt_stack[-1].append(value_444)
                                                    value_445 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_445)
                                                    value_446 = _Cell(value_445)
                                                    _stmt_stack[-1].append(value_446)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_447 = local_t2p_l1333_9295fcca58_7.get()
                                                            _stmt_stack[-1].append(value_447)
                                                            value_448 = _Cell(value_447)
                                                            _stmt_stack[-1].append(value_448)
                                                            value_449 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_448)
                                                            _stmt_stack[-1].append(value_449)
                                                            value_450 = _Cell(value_449)
                                                            _stmt_stack[-1].append(value_450)
                                                            value_451 = _Cell("innerType")
                                                            _stmt_stack[-1].append(value_451)
                                                            value_452 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_450, value_451)
                                                            _stmt_stack[-1].append(value_452)
                                                            value_453 = _Cell(value_452)
                                                            _stmt_stack[-1].append(value_453)
                                                            value_454 = _roots.keep(_Vector([value_453], 1))
                                                            local_t2p_l1346_ad29a86e6d_454 = _roots.bind(_Cell(value_454))
                                                        value_456 = _roots.keep(local_t2p_l1346_ad29a86e6d_454)
                                                        value_457 = value_456
                                                    value_458 = _Cell(value_457)
                                                    _stmt_stack[-1].append(value_458)
                                                    value_459 = _Cell("mayOutputUndefined")
                                                    _stmt_stack[-1].append(value_459)
                                                    value_460 = _Cell(True)
                                                    _stmt_stack[-1].append(value_460)
                                                    value_461 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_444, value_446, value_458, value_459, value_460)
                                                    _stmt_stack[-1].append(value_461)
                                                    value_433 = value_461
                                                else:
                                                    value_462 = True
                                                    value_463 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_462,))
                                                    _stmt_stack[-1].append(value_463)
                                                    value_433 = value_463
                                                raise _Return(value_433)
                                        value_424()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_464 = local_t2p_l1335_3202cb875a_26
                                    value_465 = value_464 <= 24
                                    if value_465:
                                        def value_466():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            with _roots.heap.statement_context:
                                                value_467 = local_t2p_l1333_9295fcca58_7.get()
                                                _stmt_stack[-1].append(value_467)
                                                value_468 = _Cell(value_467)
                                                _stmt_stack[-1].append(value_468)
                                                value_469 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_468)
                                                _stmt_stack[-1].append(value_469)
                                                value_470 = _Cell(value_469)
                                                _stmt_stack[-1].append(value_470)
                                                value_471 = _Cell("options")
                                                _stmt_stack[-1].append(value_471)
                                                value_472 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_470, value_471)
                                                _stmt_stack[-1].append(value_472)
                                                value_473 = _Cell(value_472)
                                                _stmt_stack[-1].append(value_473)
                                                value_474 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_473)
                                                if value_474:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_476 = local_t2p_l1333_9295fcca58_7.get()
                                                            _stmt_stack[-1].append(value_476)
                                                            value_477 = _Cell(value_476)
                                                            _stmt_stack[-1].append(value_477)
                                                            value_478 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_477)
                                                            _stmt_stack[-1].append(value_478)
                                                            value_479 = _Cell(value_478)
                                                            _stmt_stack[-1].append(value_479)
                                                            value_480 = _Cell("options")
                                                            _stmt_stack[-1].append(value_480)
                                                            value_481 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_479, value_480)
                                                            _stmt_stack[-1].append(value_481)
                                                            local_t2p_l1347_9a48aa4f2f_481 = value_481
                                                            _roots.scopes[-1].append(local_t2p_l1347_9a48aa4f2f_481)
                                                        with _roots.heap.statement_context:
                                                            value_483 = local_t2p_l1347_9a48aa4f2f_481
                                                            value_484 = _Cell(value_483)
                                                            _stmt_stack[-1].append(value_484)
                                                            value_485 = "some"
                                                            value_486 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_485,))
                                                            _stmt_stack[-1].append(value_486)
                                                            value_487 = _Cell(value_486)
                                                            _stmt_stack[-1].append(value_487)
                                                            value_488 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_484, value_487)
                                                            _stmt_stack[-1].append(value_488)
                                                            local_t2p_l1348_742556e8e3_488 = value_488
                                                            _roots.scopes[-1].append(local_t2p_l1348_742556e8e3_488)
                                                        with _roots.heap.statement_context:
                                                            value_490 = local_t2p_l1347_9a48aa4f2f_481
                                                            value_491 = _Cell(value_490)
                                                            _stmt_stack[-1].append(value_491)
                                                            value_492 = local_t2p_l1348_742556e8e3_488
                                                            value_493 = _Cell(value_492)
                                                            _stmt_stack[-1].append(value_493)
                                                            value_494 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_491, value_493)
                                                            _stmt_stack[-1].append(value_494)
                                                            local_t2p_l1349_ff749b0420_494 = value_494
                                                            _roots.scopes[-1].append(local_t2p_l1349_ff749b0420_494)
                                                        value_496 = local_t2p_l1349_ff749b0420_494
                                                        value_497 = _Cell(value_496)
                                                        _stmt_stack[-1].append(value_497)
                                                        value_498 = local_t2p_l1347_9a48aa4f2f_481
                                                        value_499 = _Cell(value_498)
                                                        _stmt_stack[-1].append(value_499)
                                                        value_500 = local_t2p_l1348_742556e8e3_488
                                                        value_501 = _Cell(value_500)
                                                        _stmt_stack[-1].append(value_501)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_502 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:55189")
                                                                _stmt_stack[-1].append(value_502)
                                                                value_503 = _Cell("mayOutputUndefined")
                                                                _stmt_stack[-1].append(value_503)
                                                                value_504 = _Cell(1.0)
                                                                _stmt_stack[-1].append(value_504)
                                                                value_505 = _Cell("function mayOutputUndefined(schema) {\n    const def = schema._zod.def;\n    switch (def.type) {\n        case \"string\":\n        case \"number\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"null\":\n        case \"nan\":\n        case \"date\":\n        case \"object\":\n        case \"array\":\n        case \"tuple\":\n        case \"record\":\n        case \"map\":\n        case \"set\":\n        case \"file\":\n        case \"template_literal\":\n        case \"never\":\n        case \"success\":\n            return false;\n        case \"literal\":\n            return !!def.values?.includes(undefined);\n        case \"enum\":\n            return !!schema._zod.values?.has(undefined);\n        case \"optional\":\n            return true;\n        case \"nullable\":\n        case \"readonly\":\n        case \"nonoptional\":\n            return def.innerType ? mayOutputUndefined(def.innerType) : true;\n        case \"union\":\n            return def.options ? def.options.some(mayOutputUndefined) : true;\n        case \"intersection\":\n            return !def.left || !def.right || mayOutputUndefined(def.left) || mayOutputUndefined(def.right);\n        case \"pipe\":\n            return def.out ? mayOutputUndefined(def.out) : true;\n        default:\n            // any/unknown/undefined/void/default/prefault/transform/custom/lazy/catch\n            return true;\n    }\n}")
                                                                _stmt_stack[-1].append(value_505)
                                                                value_506 = _Cell(True)
                                                                _stmt_stack[-1].append(value_506)
                                                                value_507 = _Cell(True)
                                                                _stmt_stack[-1].append(value_507)
                                                                def value_508():
                                                                    def invoke(argument0, argument1, argument2, argument3):
                                                                        return unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                    def clone():
                                                                        return value_508()
                                                                    return _Function(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86, invoke, clone, state._function_code(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86), (state, ))
                                                                value_509 = _roots.keep(value_508())
                                                                value_510 = _Cell(value_509)
                                                                _stmt_stack[-1].append(value_510)
                                                                value_511 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_502, value_503, value_504, value_505, value_506, value_507, value_510)
                                                                _stmt_stack[-1].append(value_511)
                                                                value_512 = _Cell(value_511)
                                                                _stmt_stack[-1].append(value_512)
                                                                value_513 = _roots.keep(_Vector([value_512], 1))
                                                                local_t2p_l1350_ddfdc68450_513 = _roots.bind(_Cell(value_513))
                                                            value_515 = _roots.keep(local_t2p_l1350_ddfdc68450_513)
                                                            value_516 = value_515
                                                        value_517 = _Cell(value_516)
                                                        _stmt_stack[-1].append(value_517)
                                                        value_518 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_497, value_499, value_501, value_517)
                                                        _stmt_stack[-1].append(value_518)
                                                        value_519 = value_518
                                                    value_475 = value_519
                                                else:
                                                    value_520 = True
                                                    value_521 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_520,))
                                                    _stmt_stack[-1].append(value_521)
                                                    value_475 = value_521
                                                raise _Return(value_475)
                                        value_466()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_522 = local_t2p_l1335_3202cb875a_26
                                    value_523 = value_522 <= 25
                                    if value_523:
                                        def value_524():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_525 = local_t2p_l1333_9295fcca58_7.get()
                                                        _stmt_stack[-1].append(value_525)
                                                        value_526 = _Cell(value_525)
                                                        _stmt_stack[-1].append(value_526)
                                                        value_527 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_526)
                                                        _stmt_stack[-1].append(value_527)
                                                        value_528 = _Cell(value_527)
                                                        _stmt_stack[-1].append(value_528)
                                                        value_529 = _Cell("left")
                                                        _stmt_stack[-1].append(value_529)
                                                        value_530 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_528, value_529)
                                                        _stmt_stack[-1].append(value_530)
                                                        value_531 = _Cell(value_530)
                                                        _stmt_stack[-1].append(value_531)
                                                        value_532 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_531)
                                                        value_533 = not (value_532)
                                                        value_534 = value_533
                                                        value_535 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_534,))
                                                        _stmt_stack[-1].append(value_535)
                                                        local_t2p_l1351_23c3010850_535 = _roots.bind(_Cell(value_535))
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_537 = True
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_537:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_538 = local_t2p_l1351_23c3010850_535.get()
                                                                    _stmt_stack[-1].append(value_538)
                                                                    value_539 = _Cell(value_538)
                                                                    _stmt_stack[-1].append(value_539)
                                                                    value_540 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_539)
                                                                    value_541 = not (value_540)
                                                                    if value_541:
                                                                        with _roots.heap.statement_context:
                                                                            value_542 = local_t2p_l1333_9295fcca58_7.get()
                                                                            _stmt_stack[-1].append(value_542)
                                                                            value_543 = _Cell(value_542)
                                                                            _stmt_stack[-1].append(value_543)
                                                                            value_544 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_543)
                                                                            _stmt_stack[-1].append(value_544)
                                                                            value_545 = _Cell(value_544)
                                                                            _stmt_stack[-1].append(value_545)
                                                                            value_546 = _Cell("right")
                                                                            _stmt_stack[-1].append(value_546)
                                                                            value_547 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_545, value_546)
                                                                            _stmt_stack[-1].append(value_547)
                                                                            value_548 = _Cell(value_547)
                                                                            _stmt_stack[-1].append(value_548)
                                                                            value_549 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_548)
                                                                            value_550 = not (value_549)
                                                                            value_551 = value_550
                                                                            value_552 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_551,))
                                                                            _stmt_stack[-1].append(value_552)
                                                                            local_t2p_l1351_23c3010850_535.value = value_552
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_553 = local_t2p_l1351_23c3010850_535.get()
                                                                    _stmt_stack[-1].append(value_553)
                                                                    value_554 = _Cell(value_553)
                                                                    _stmt_stack[-1].append(value_554)
                                                                    value_555 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_554)
                                                                    value_556 = not (value_555)
                                                                    if value_556:
                                                                        with _roots.heap.statement_context:
                                                                            value_557 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:55189")
                                                                            _stmt_stack[-1].append(value_557)
                                                                            value_558 = _Cell("mayOutputUndefined")
                                                                            _stmt_stack[-1].append(value_558)
                                                                            value_559 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_559)
                                                                            value_560 = _Cell("function mayOutputUndefined(schema) {\n    const def = schema._zod.def;\n    switch (def.type) {\n        case \"string\":\n        case \"number\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"null\":\n        case \"nan\":\n        case \"date\":\n        case \"object\":\n        case \"array\":\n        case \"tuple\":\n        case \"record\":\n        case \"map\":\n        case \"set\":\n        case \"file\":\n        case \"template_literal\":\n        case \"never\":\n        case \"success\":\n            return false;\n        case \"literal\":\n            return !!def.values?.includes(undefined);\n        case \"enum\":\n            return !!schema._zod.values?.has(undefined);\n        case \"optional\":\n            return true;\n        case \"nullable\":\n        case \"readonly\":\n        case \"nonoptional\":\n            return def.innerType ? mayOutputUndefined(def.innerType) : true;\n        case \"union\":\n            return def.options ? def.options.some(mayOutputUndefined) : true;\n        case \"intersection\":\n            return !def.left || !def.right || mayOutputUndefined(def.left) || mayOutputUndefined(def.right);\n        case \"pipe\":\n            return def.out ? mayOutputUndefined(def.out) : true;\n        default:\n            // any/unknown/undefined/void/default/prefault/transform/custom/lazy/catch\n            return true;\n    }\n}")
                                                                            _stmt_stack[-1].append(value_560)
                                                                            value_561 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_561)
                                                                            value_562 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_562)
                                                                            def value_563():
                                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                                    return unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                def clone():
                                                                                    return value_563()
                                                                                return _Function(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86, invoke, clone, state._function_code(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86), (state, ))
                                                                            value_564 = _roots.keep(value_563())
                                                                            value_565 = _Cell(value_564)
                                                                            _stmt_stack[-1].append(value_565)
                                                                            value_566 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_557, value_558, value_559, value_560, value_561, value_562, value_565)
                                                                            _stmt_stack[-1].append(value_566)
                                                                            value_567 = _Cell(value_566)
                                                                            _stmt_stack[-1].append(value_567)
                                                                            value_568 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_568)
                                                                            value_569 = _Cell(value_568)
                                                                            _stmt_stack[-1].append(value_569)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_570 = local_t2p_l1333_9295fcca58_7.get()
                                                                                    _stmt_stack[-1].append(value_570)
                                                                                    value_571 = _Cell(value_570)
                                                                                    _stmt_stack[-1].append(value_571)
                                                                                    value_572 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_571)
                                                                                    _stmt_stack[-1].append(value_572)
                                                                                    value_573 = _Cell(value_572)
                                                                                    _stmt_stack[-1].append(value_573)
                                                                                    value_574 = _Cell("left")
                                                                                    _stmt_stack[-1].append(value_574)
                                                                                    value_575 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_573, value_574)
                                                                                    _stmt_stack[-1].append(value_575)
                                                                                    value_576 = _Cell(value_575)
                                                                                    _stmt_stack[-1].append(value_576)
                                                                                    value_577 = _roots.keep(_Vector([value_576], 1))
                                                                                    local_t2p_l1352_e7558644dc_577 = _roots.bind(_Cell(value_577))
                                                                                value_579 = _roots.keep(local_t2p_l1352_e7558644dc_577)
                                                                                value_580 = value_579
                                                                            value_581 = _Cell(value_580)
                                                                            _stmt_stack[-1].append(value_581)
                                                                            value_582 = _Cell("mayOutputUndefined")
                                                                            _stmt_stack[-1].append(value_582)
                                                                            value_583 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_583)
                                                                            value_584 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_567, value_569, value_581, value_582, value_583)
                                                                            _stmt_stack[-1].append(value_584)
                                                                            local_t2p_l1351_23c3010850_535.value = value_584
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_585 = local_t2p_l1351_23c3010850_535.get()
                                                                    _stmt_stack[-1].append(value_585)
                                                                    value_586 = _Cell(value_585)
                                                                    _stmt_stack[-1].append(value_586)
                                                                    value_587 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_586)
                                                                    value_588 = not (value_587)
                                                                    if value_588:
                                                                        with _roots.heap.statement_context:
                                                                            value_589 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:55189")
                                                                            _stmt_stack[-1].append(value_589)
                                                                            value_590 = _Cell("mayOutputUndefined")
                                                                            _stmt_stack[-1].append(value_590)
                                                                            value_591 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_591)
                                                                            value_592 = _Cell("function mayOutputUndefined(schema) {\n    const def = schema._zod.def;\n    switch (def.type) {\n        case \"string\":\n        case \"number\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"null\":\n        case \"nan\":\n        case \"date\":\n        case \"object\":\n        case \"array\":\n        case \"tuple\":\n        case \"record\":\n        case \"map\":\n        case \"set\":\n        case \"file\":\n        case \"template_literal\":\n        case \"never\":\n        case \"success\":\n            return false;\n        case \"literal\":\n            return !!def.values?.includes(undefined);\n        case \"enum\":\n            return !!schema._zod.values?.has(undefined);\n        case \"optional\":\n            return true;\n        case \"nullable\":\n        case \"readonly\":\n        case \"nonoptional\":\n            return def.innerType ? mayOutputUndefined(def.innerType) : true;\n        case \"union\":\n            return def.options ? def.options.some(mayOutputUndefined) : true;\n        case \"intersection\":\n            return !def.left || !def.right || mayOutputUndefined(def.left) || mayOutputUndefined(def.right);\n        case \"pipe\":\n            return def.out ? mayOutputUndefined(def.out) : true;\n        default:\n            // any/unknown/undefined/void/default/prefault/transform/custom/lazy/catch\n            return true;\n    }\n}")
                                                                            _stmt_stack[-1].append(value_592)
                                                                            value_593 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_593)
                                                                            value_594 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_594)
                                                                            def value_595():
                                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                                    return unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                def clone():
                                                                                    return value_595()
                                                                                return _Function(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86, invoke, clone, state._function_code(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86), (state, ))
                                                                            value_596 = _roots.keep(value_595())
                                                                            value_597 = _Cell(value_596)
                                                                            _stmt_stack[-1].append(value_597)
                                                                            value_598 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_589, value_590, value_591, value_592, value_593, value_594, value_597)
                                                                            _stmt_stack[-1].append(value_598)
                                                                            value_599 = _Cell(value_598)
                                                                            _stmt_stack[-1].append(value_599)
                                                                            value_600 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_600)
                                                                            value_601 = _Cell(value_600)
                                                                            _stmt_stack[-1].append(value_601)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_602 = local_t2p_l1333_9295fcca58_7.get()
                                                                                    _stmt_stack[-1].append(value_602)
                                                                                    value_603 = _Cell(value_602)
                                                                                    _stmt_stack[-1].append(value_603)
                                                                                    value_604 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_603)
                                                                                    _stmt_stack[-1].append(value_604)
                                                                                    value_605 = _Cell(value_604)
                                                                                    _stmt_stack[-1].append(value_605)
                                                                                    value_606 = _Cell("right")
                                                                                    _stmt_stack[-1].append(value_606)
                                                                                    value_607 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_605, value_606)
                                                                                    _stmt_stack[-1].append(value_607)
                                                                                    value_608 = _Cell(value_607)
                                                                                    _stmt_stack[-1].append(value_608)
                                                                                    value_609 = _roots.keep(_Vector([value_608], 1))
                                                                                    local_t2p_l1353_bd557e7b70_609 = _roots.bind(_Cell(value_609))
                                                                                value_611 = _roots.keep(local_t2p_l1353_bd557e7b70_609)
                                                                                value_612 = value_611
                                                                            value_613 = _Cell(value_612)
                                                                            _stmt_stack[-1].append(value_613)
                                                                            value_614 = _Cell("mayOutputUndefined")
                                                                            _stmt_stack[-1].append(value_614)
                                                                            value_615 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_615)
                                                                            value_616 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_599, value_601, value_613, value_614, value_615)
                                                                            _stmt_stack[-1].append(value_616)
                                                                            local_t2p_l1351_23c3010850_535.value = value_616
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    raise _Break()
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                pass
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                                    value_617 = local_t2p_l1351_23c3010850_535.get()
                                                    _stmt_stack[-1].append(value_617)
                                                    value_618 = value_617
                                                raise _Return(value_618)
                                        value_524()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_619 = local_t2p_l1335_3202cb875a_26
                                    value_620 = value_619 <= 26
                                    if value_620:
                                        def value_621():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            with _roots.heap.statement_context:
                                                value_622 = local_t2p_l1333_9295fcca58_7.get()
                                                _stmt_stack[-1].append(value_622)
                                                value_623 = _Cell(value_622)
                                                _stmt_stack[-1].append(value_623)
                                                value_624 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_623)
                                                _stmt_stack[-1].append(value_624)
                                                value_625 = _Cell(value_624)
                                                _stmt_stack[-1].append(value_625)
                                                value_626 = _Cell("out")
                                                _stmt_stack[-1].append(value_626)
                                                value_627 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_625, value_626)
                                                _stmt_stack[-1].append(value_627)
                                                value_628 = _Cell(value_627)
                                                _stmt_stack[-1].append(value_628)
                                                value_629 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_628)
                                                if value_629:
                                                    value_631 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:55189")
                                                    _stmt_stack[-1].append(value_631)
                                                    value_632 = _Cell("mayOutputUndefined")
                                                    _stmt_stack[-1].append(value_632)
                                                    value_633 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_633)
                                                    value_634 = _Cell("function mayOutputUndefined(schema) {\n    const def = schema._zod.def;\n    switch (def.type) {\n        case \"string\":\n        case \"number\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"null\":\n        case \"nan\":\n        case \"date\":\n        case \"object\":\n        case \"array\":\n        case \"tuple\":\n        case \"record\":\n        case \"map\":\n        case \"set\":\n        case \"file\":\n        case \"template_literal\":\n        case \"never\":\n        case \"success\":\n            return false;\n        case \"literal\":\n            return !!def.values?.includes(undefined);\n        case \"enum\":\n            return !!schema._zod.values?.has(undefined);\n        case \"optional\":\n            return true;\n        case \"nullable\":\n        case \"readonly\":\n        case \"nonoptional\":\n            return def.innerType ? mayOutputUndefined(def.innerType) : true;\n        case \"union\":\n            return def.options ? def.options.some(mayOutputUndefined) : true;\n        case \"intersection\":\n            return !def.left || !def.right || mayOutputUndefined(def.left) || mayOutputUndefined(def.right);\n        case \"pipe\":\n            return def.out ? mayOutputUndefined(def.out) : true;\n        default:\n            // any/unknown/undefined/void/default/prefault/transform/custom/lazy/catch\n            return true;\n    }\n}")
                                                    _stmt_stack[-1].append(value_634)
                                                    value_635 = _Cell(True)
                                                    _stmt_stack[-1].append(value_635)
                                                    value_636 = _Cell(True)
                                                    _stmt_stack[-1].append(value_636)
                                                    def value_637():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_637()
                                                        return _Function(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86, invoke, clone, state._function_code(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_644e1e8f86), (state, ))
                                                    value_638 = _roots.keep(value_637())
                                                    value_639 = _Cell(value_638)
                                                    _stmt_stack[-1].append(value_639)
                                                    value_640 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_631, value_632, value_633, value_634, value_635, value_636, value_639)
                                                    _stmt_stack[-1].append(value_640)
                                                    value_641 = _Cell(value_640)
                                                    _stmt_stack[-1].append(value_641)
                                                    value_642 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_642)
                                                    value_643 = _Cell(value_642)
                                                    _stmt_stack[-1].append(value_643)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_644 = local_t2p_l1333_9295fcca58_7.get()
                                                            _stmt_stack[-1].append(value_644)
                                                            value_645 = _Cell(value_644)
                                                            _stmt_stack[-1].append(value_645)
                                                            value_646 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_645)
                                                            _stmt_stack[-1].append(value_646)
                                                            value_647 = _Cell(value_646)
                                                            _stmt_stack[-1].append(value_647)
                                                            value_648 = _Cell("out")
                                                            _stmt_stack[-1].append(value_648)
                                                            value_649 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_647, value_648)
                                                            _stmt_stack[-1].append(value_649)
                                                            value_650 = _Cell(value_649)
                                                            _stmt_stack[-1].append(value_650)
                                                            value_651 = _roots.keep(_Vector([value_650], 1))
                                                            local_t2p_l1354_a2d2b0bb8e_651 = _roots.bind(_Cell(value_651))
                                                        value_653 = _roots.keep(local_t2p_l1354_a2d2b0bb8e_651)
                                                        value_654 = value_653
                                                    value_655 = _Cell(value_654)
                                                    _stmt_stack[-1].append(value_655)
                                                    value_656 = _Cell("mayOutputUndefined")
                                                    _stmt_stack[-1].append(value_656)
                                                    value_657 = _Cell(True)
                                                    _stmt_stack[-1].append(value_657)
                                                    value_658 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_641, value_643, value_655, value_656, value_657)
                                                    _stmt_stack[-1].append(value_658)
                                                    value_630 = value_658
                                                else:
                                                    value_659 = True
                                                    value_660 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_659,))
                                                    _stmt_stack[-1].append(value_660)
                                                    value_630 = value_660
                                                raise _Return(value_630)
                                        value_621()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_661 = local_t2p_l1335_3202cb875a_26
                                    value_662 = value_661 <= 27
                                    if value_662:
                                        def value_663():
                                            nonlocal local_t2p_l1335_3202cb875a_26
                                            _stmt_stack.append([])
                                            try:
                                                value_664 = True
                                                value_665 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_664,))
                                                _stmt_stack[-1].append(value_665)
                                                raise _Return(value_665)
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
                                        value_663()
                                    else:
                                        pass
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
                            except _Thrown as value_29:
                                if value_29.type_key == "_exception_f53cce9e6bc17f":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1355_cc238665f7_665 = _roots.bind(_Cell(value_29.value))
                                else:
                                    raise
                        except BaseException as value_29:
                            value_28 = value_29
                        if not isinstance(value_28, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_28):
                                    pass
                            except BaseException as value_29:
                                value_28 = value_29
                        if value_28 is not None:
                            raise value_28
            _stmt_stack.append([])
            try:
                value_667 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_667)
                raise _Return(value_667)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1a32e8da31 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1a32e8da31(state, local_t2p_l1712_3c4a552f24_0, local_t2p_l1713_0e73cc2573_1, local_t2p_l1714_0656b8ade9_2, local_t2p_l1715_87f095d5a5_3, local_t2p_l1716_01c8f5e0f8_4, local_t2p_l1717_aa343da678_5, local_t2p_l1718_b778939fb9_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1a32e8da31"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a32e8da31, unit_00ad6fb9aff2, unit_232313f05355, unit_2fd2b32da27f, unit_3096248fcb8f, unit_4d89f1d7a209, unit_67ea2f6cc884, unit_8bbb157562b1, unit_932fa0dc201b, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_e96060603661, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563, unit_ffbe78d6f837
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a32e8da31:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_a as unit_ffbe78d6f837
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a32e8da31 = True
    with state._heap.frame(state, (local_t2p_l1712_3c4a552f24_0, local_t2p_l1713_0e73cc2573_1, local_t2p_l1714_0656b8ade9_2, local_t2p_l1715_87f095d5a5_3, local_t2p_l1716_01c8f5e0f8_4, local_t2p_l1717_aa343da678_5, local_t2p_l1718_b778939fb9_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("def")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1719_f3dbdfe22f_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1719_f3dbdfe22f_10)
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
                value_12 = _Cell("options")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1720_a205effc23_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1720_a205effc23_14)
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
                value_16 = _Cell("allLiterals")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1721_2091e83c55_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1721_2091e83c55_18)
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
                value_20 = _Cell("outputVar")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l1722_6f7e1af8a8_22 = _roots.bind(_Cell(value_22))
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
                value_24 = local_t2p_l1719_f3dbdfe22f_10
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1717_aa343da678_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("_zod")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("def")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_33)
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
                value_35 = local_t2p_l1720_a205effc23_14
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l1719_f3dbdfe22f_10
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("options")
                _stmt_stack[-1].append(value_41)
                value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_43)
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
                value_45 = local_t2p_l1719_f3dbdfe22f_10
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("discriminator")
                _stmt_stack[-1].append(value_49)
                value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_51)
                if value_52:
                    _stmt_stack.append([])
                    try:
                        value_53 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:70184")
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("generateDiscriminatedUnionCheck")
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(4.0)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell("function generateDiscriminatedUnionCheck(doc, ctx, def, accessor) {\n    if (def.unionFallback) {\n        throw new ZodCompileUnsupportedError(\"discriminated union with unionFallback\");\n    }\n    if (def.options.length === 0) {\n        doc.write(\"return INVALID;\");\n        return accessor;\n    }\n    const discVar = newVar(ctx);\n    const outputVar = newVar(ctx);\n    doc.write(`const ${discVar} = ${accessor}?.[${util.esc(def.discriminator)}];`);\n    doc.write(`let ${outputVar};`);\n    let firstBranch = true;\n    const claimed = new Set();\n    for (const option of def.options) {\n        const values = option._zod.propValues?.[def.discriminator];\n        if (!values || values.size === 0) {\n            throw new ZodCompileUnsupportedError(\"discriminated union option without static discriminator values\");\n        }\n        // let the interpreter handle collisions instead of compiling first-match dispatch\n        for (const value of values) {\n            if (claimed.has(value)) {\n                throw new ZodCompileUnsupportedError(`duplicate discriminator value ${String(value)}`);\n            }\n            claimed.add(value);\n        }\n        const conditions = Array.from(values, (value) => literalEquality(ctx, discVar, value));\n        const prefix = firstBranch ? \"if\" : \"else if\";\n        doc.write(`${prefix} (${conditions.join(\" || \")}) {`);\n        doc.indented((d) => {\n            const branchOutput = generateCheck(d, ctx, option, accessor);\n            d.write(`${outputVar} = ${branchOutput};`);\n        });\n        doc.write(`}`);\n        firstBranch = false;\n    }\n    doc.write(`else { return INVALID; }`);\n    return outputVar;\n}")
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(True)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(True)
                        _stmt_stack[-1].append(value_58)
                        def value_59():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_77489fb947(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_59()
                            return _Function(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_77489fb947, invoke, clone, state._function_code(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_77489fb947), (state, ))
                        value_60 = _roots.keep(value_59())
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_53, value_54, value_55, value_56, value_57, value_58, value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_66 = local_t2p_l1715_87f095d5a5_3.get()
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = local_t2p_l1716_01c8f5e0f8_4.get()
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = local_t2p_l1719_f3dbdfe22f_10
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = local_t2p_l1718_b778939fb9_6.get()
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = _roots.keep(_Vector([value_67, value_69, value_73, value_75], 4))
                                local_t2p_l1723_8c3b309948_76 = _roots.bind(_Cell(value_76))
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
                            value_78 = _roots.keep(local_t2p_l1723_8c3b309948_76)
                            value_79 = value_78
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell("generateDiscriminatedUnionCheck")
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(True)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_63, value_65, value_80, value_81, value_82)
                        _stmt_stack[-1].append(value_83)
                        raise _Return(value_83)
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
                else:
                    pass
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
                value_84 = local_t2p_l1719_f3dbdfe22f_10
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell("inclusive")
                _stmt_stack[-1].append(value_88)
                value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_87, value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = False
                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_91,))
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_90, value_93)
                value_95 = value_94
                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_95,))
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_97)
                if value_98:
                    _stmt_stack.append([])
                    try:
                        value_99 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb.get()
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell("ZodCompileUnsupportedError")
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_100, value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        with _roots.heap.scope_context:
                            try:
                                value_104 = "exclusive unions (z.xor)"
                                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                                value_106 = _Cell(value_105)
                                value_107 = _Vector([value_106], 1)
                                local_t2p_l1724_6f8d172757_107 = _roots.bind(_Cell(value_107))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_109 = _roots.keep(local_t2p_l1724_6f8d172757_107)
                            value_110 = value_109
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_103, value_111)
                        _stmt_stack[-1].append(value_112)
                        raise _Thrown("_exception_e18b50ad06c684", value_112, True)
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
                else:
                    pass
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
                value_113 = local_t2p_l1720_a205effc23_14
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell("length")
                _stmt_stack[-1].append(value_117)
                value_118 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_116, value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = 0.0
                value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_120,))
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_119, value_122)
                value_124 = value_123
                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_124,))
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_126)
                if value_127:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_128 = local_t2p_l1715_87f095d5a5_3.get()
                                local_t2p_l1725_8f6917fb6b_128 = value_128
                                _roots.scopes[-1].append(local_t2p_l1725_8f6917fb6b_128)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_130 = local_t2p_l1725_8f6917fb6b_128
                                value_131 = _Cell(value_130)
                                _stmt_stack[-1].append(value_131)
                                value_132 = "write"
                                value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                                _stmt_stack[-1].append(value_133)
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_131, value_134)
                                _stmt_stack[-1].append(value_135)
                                local_t2p_l1726_00abcf0e1f_135 = value_135
                                _roots.scopes[-1].append(local_t2p_l1726_00abcf0e1f_135)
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
                                value_137 = local_t2p_l1725_8f6917fb6b_128
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = local_t2p_l1726_00abcf0e1f_135
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_138, value_140)
                                _stmt_stack[-1].append(value_141)
                                local_t2p_l1727_5c9ab8bba3_141 = value_141
                                _roots.scopes[-1].append(local_t2p_l1727_5c9ab8bba3_141)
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
                            value_143 = local_t2p_l1727_5c9ab8bba3_141
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = local_t2p_l1725_8f6917fb6b_128
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = local_t2p_l1726_00abcf0e1f_135
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            with _roots.heap.scope_context:
                                try:
                                    value_149 = "return INVALID;"
                                    value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_149,))
                                    value_151 = _Cell(value_150)
                                    value_152 = _Vector([value_151], 1)
                                    local_t2p_l1728_bc9a76fea5_152 = _roots.bind(_Cell(value_152))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_154 = _roots.keep(local_t2p_l1728_bc9a76fea5_152)
                                value_155 = value_154
                            value_156 = _Cell(value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_144, value_146, value_148, value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = value_157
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
                        value_159 = local_t2p_l1718_b778939fb9_6.get()
                        _stmt_stack[-1].append(value_159)
                        raise _Return(value_159)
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
                else:
                    pass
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
                value_160 = local_t2p_l1720_a205effc23_14
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell("length")
                _stmt_stack[-1].append(value_164)
                value_165 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_163, value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = 1.0
                value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_167,))
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_166, value_169)
                value_171 = value_170
                value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_171,))
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_173)
                if value_174:
                    _stmt_stack.append([])
                    try:
                        value_175 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243")
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell("generateCheck")
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell(4.0)
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell("function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}")
                        _stmt_stack[-1].append(value_178)
                        value_179 = _Cell(True)
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell(True)
                        _stmt_stack[-1].append(value_180)
                        def value_181():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_181()
                            return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
                        value_182 = _roots.keep(value_181())
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_175, value_176, value_177, value_178, value_179, value_180, value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_186)
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_188 = local_t2p_l1715_87f095d5a5_3.get()
                                _stmt_stack[-1].append(value_188)
                                value_189 = _Cell(value_188)
                                _stmt_stack[-1].append(value_189)
                                value_190 = local_t2p_l1716_01c8f5e0f8_4.get()
                                _stmt_stack[-1].append(value_190)
                                value_191 = _Cell(value_190)
                                _stmt_stack[-1].append(value_191)
                                value_192 = local_t2p_l1720_a205effc23_14
                                value_193 = _Cell(value_192)
                                _stmt_stack[-1].append(value_193)
                                value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193)
                                _stmt_stack[-1].append(value_194)
                                value_195 = _Cell(value_194)
                                _stmt_stack[-1].append(value_195)
                                value_196 = 0.0
                                value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_196,))
                                _stmt_stack[-1].append(value_197)
                                value_198 = _Cell(value_197)
                                _stmt_stack[-1].append(value_198)
                                value_199 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_195, value_198)
                                _stmt_stack[-1].append(value_199)
                                value_200 = _Cell(value_199)
                                _stmt_stack[-1].append(value_200)
                                value_201 = local_t2p_l1718_b778939fb9_6.get()
                                _stmt_stack[-1].append(value_201)
                                value_202 = _Cell(value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = _roots.keep(_Vector([value_189, value_191, value_200, value_202], 4))
                                local_t2p_l1729_d5fb8267a7_203 = _roots.bind(_Cell(value_203))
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
                            value_205 = _roots.keep(local_t2p_l1729_d5fb8267a7_203)
                            value_206 = value_205
                        value_207 = _Cell(value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = _Cell("generateCheck")
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell(True)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_185, value_187, value_207, value_208, value_209)
                        _stmt_stack[-1].append(value_210)
                        raise _Return(value_210)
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
                else:
                    pass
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
                value_211 = local_t2p_l1721_2091e83c55_18
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_213 = local_t2p_l1720_a205effc23_14
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_214)
                        _stmt_stack[-1].append(value_215)
                        local_t2p_l1730_05bb28ad5a_215 = value_215
                        _roots.scopes[-1].append(local_t2p_l1730_05bb28ad5a_215)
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
                        value_217 = local_t2p_l1730_05bb28ad5a_215
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = "every"
                        value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_219,))
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell(value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_218, value_221)
                        _stmt_stack[-1].append(value_222)
                        local_t2p_l1731_c24e0893ea_222 = value_222
                        _roots.scopes[-1].append(local_t2p_l1731_c24e0893ea_222)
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
                        value_224 = local_t2p_l1730_05bb28ad5a_215
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        value_226 = local_t2p_l1731_c24e0893ea_222
                        value_227 = _Cell(value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_225, value_227)
                        _stmt_stack[-1].append(value_228)
                        local_t2p_l1732_87c7f8248c_228 = value_228
                        _roots.scopes[-1].append(local_t2p_l1732_87c7f8248c_228)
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
                    value_230 = local_t2p_l1732_87c7f8248c_228
                    value_231 = _Cell(value_230)
                    _stmt_stack[-1].append(value_231)
                    value_232 = local_t2p_l1730_05bb28ad5a_215
                    value_233 = _Cell(value_232)
                    _stmt_stack[-1].append(value_233)
                    value_234 = local_t2p_l1731_c24e0893ea_222
                    value_235 = _Cell(value_234)
                    _stmt_stack[-1].append(value_235)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_236 = _Cell("")
                            _stmt_stack[-1].append(value_236)
                            value_237 = _Cell(1.0)
                            _stmt_stack[-1].append(value_237)
                            value_238 = _Cell("(opt) => opt._zod.def.type === \"literal\" && !opt._zod.def.checks?.length")
                            _stmt_stack[-1].append(value_238)
                            value_239 = _Cell(False)
                            _stmt_stack[-1].append(value_239)
                            value_240 = _Cell(True)
                            _stmt_stack[-1].append(value_240)
                            def value_241():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_aaf223dfa6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_241()
                                return _Function(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_aaf223dfa6, invoke, clone, state._function_code(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_aaf223dfa6), (state, ))
                            value_242 = _roots.keep(value_241())
                            value_243 = _Cell(value_242)
                            _stmt_stack[-1].append(value_243)
                            value_244 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_236, value_237, value_238, value_239, value_240, value_243)
                            _stmt_stack[-1].append(value_244)
                            value_245 = _Cell(value_244)
                            _stmt_stack[-1].append(value_245)
                            value_246 = _roots.keep(_Vector([value_245], 1))
                            local_t2p_l1733_9f592727ef_246 = _roots.bind(_Cell(value_246))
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
                        value_248 = _roots.keep(local_t2p_l1733_9f592727ef_246)
                        value_249 = value_248
                    value_250 = _Cell(value_249)
                    _stmt_stack[-1].append(value_250)
                    value_251 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_231, value_233, value_235, value_250)
                    _stmt_stack[-1].append(value_251)
                    value_252 = value_251
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_212, value_253)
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
            with _roots.heap.statement_context:
                value_255 = local_t2p_l1721_2091e83c55_18
                value_256 = _Cell(value_255)
                _stmt_stack[-1].append(value_256)
                value_257 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_256)
                _stmt_stack[-1].append(value_257)
                value_258 = _Cell(value_257)
                _stmt_stack[-1].append(value_258)
                value_259 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_258)
                if value_259:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_260 = _Cell("values")
                            _stmt_stack[-1].append(value_260)
                            value_261 = _Cell(False)
                            _stmt_stack[-1].append(value_261)
                            value_262 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_260, value_261)
                            _stmt_stack[-1].append(value_262)
                            local_t2p_l1734_7752b93034_262 = value_262
                            _roots.scopes[-1].append(local_t2p_l1734_7752b93034_262)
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
                            value_264 = _Cell("valuesConst")
                            _stmt_stack[-1].append(value_264)
                            value_265 = _Cell(False)
                            _stmt_stack[-1].append(value_265)
                            value_266 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_264, value_265)
                            _stmt_stack[-1].append(value_266)
                            local_t2p_l1735_548abfbf50_266 = value_266
                            _roots.scopes[-1].append(local_t2p_l1735_548abfbf50_266)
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
                        with _roots.heap.statement_context:
                            value_268 = local_t2p_l1734_7752b93034_262
                            value_269 = _Cell(value_268)
                            _stmt_stack[-1].append(value_269)
                            value_270 = _Cell("Set")
                            _stmt_stack[-1].append(value_270)
                            value_271 = _Cell(True)
                            _stmt_stack[-1].append(value_271)
                            value_272 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_270, value_271)
                            _stmt_stack[-1].append(value_272)
                            value_273 = _Cell(value_272)
                            _stmt_stack[-1].append(value_273)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_274 = local_t2p_l1720_a205effc23_14
                                            value_275 = _Cell(value_274)
                                            _stmt_stack[-1].append(value_275)
                                            value_276 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_275)
                                            _stmt_stack[-1].append(value_276)
                                            local_t2p_l1736_d5257b47c1_276 = value_276
                                            _roots.scopes[-1].append(local_t2p_l1736_d5257b47c1_276)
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
                                            value_278 = local_t2p_l1736_d5257b47c1_276
                                            value_279 = _Cell(value_278)
                                            _stmt_stack[-1].append(value_279)
                                            value_280 = "flatMap"
                                            value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_280,))
                                            _stmt_stack[-1].append(value_281)
                                            value_282 = _Cell(value_281)
                                            _stmt_stack[-1].append(value_282)
                                            value_283 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_279, value_282)
                                            _stmt_stack[-1].append(value_283)
                                            local_t2p_l1737_c8d83a8490_283 = value_283
                                            _roots.scopes[-1].append(local_t2p_l1737_c8d83a8490_283)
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
                                            value_285 = local_t2p_l1736_d5257b47c1_276
                                            value_286 = _Cell(value_285)
                                            _stmt_stack[-1].append(value_286)
                                            value_287 = local_t2p_l1737_c8d83a8490_283
                                            value_288 = _Cell(value_287)
                                            _stmt_stack[-1].append(value_288)
                                            value_289 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_286, value_288)
                                            _stmt_stack[-1].append(value_289)
                                            local_t2p_l1738_b927b68822_289 = value_289
                                            _roots.scopes[-1].append(local_t2p_l1738_b927b68822_289)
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
                                        value_291 = local_t2p_l1738_b927b68822_289
                                        value_292 = _Cell(value_291)
                                        _stmt_stack[-1].append(value_292)
                                        value_293 = local_t2p_l1736_d5257b47c1_276
                                        value_294 = _Cell(value_293)
                                        _stmt_stack[-1].append(value_294)
                                        value_295 = local_t2p_l1737_c8d83a8490_283
                                        value_296 = _Cell(value_295)
                                        _stmt_stack[-1].append(value_296)
                                        def value_297():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_298 = _Cell("")
                                                    _stmt_stack[-1].append(value_298)
                                                    value_299 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_299)
                                                    value_300 = _Cell("(opt) => opt._zod.def.values")
                                                    _stmt_stack[-1].append(value_300)
                                                    value_301 = _Cell(False)
                                                    _stmt_stack[-1].append(value_301)
                                                    value_302 = _Cell(True)
                                                    _stmt_stack[-1].append(value_302)
                                                    def value_303():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_2248127ecb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_303()
                                                        return _Function(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_2248127ecb, invoke, clone, state._function_code(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_2248127ecb), (state, ))
                                                    value_304 = _roots.keep(value_303())
                                                    value_305 = _Cell(value_304)
                                                    _stmt_stack[-1].append(value_305)
                                                    value_306 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_298, value_299, value_300, value_301, value_302, value_305)
                                                    _stmt_stack[-1].append(value_306)
                                                    value_307 = _Cell(value_306)
                                                    _stmt_stack[-1].append(value_307)
                                                    value_308 = _roots.keep(_Vector([value_307], 1))
                                                    local_t2p_l1739_18e2cbe73b_308 = _roots.bind(_Cell(value_308))
                                                value_310 = _roots.keep(local_t2p_l1739_18e2cbe73b_308)
                                                value_311 = value_310
                                            return value_311
                                        value_312 = _roots.keep(value_297())
                                        value_313 = _Cell(value_312)
                                        _stmt_stack[-1].append(value_313)
                                        value_314 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_292, value_294, value_296, value_313)
                                        _stmt_stack[-1].append(value_314)
                                        value_315 = value_314
                                    value_316 = _Cell(value_315)
                                    _stmt_stack[-1].append(value_316)
                                    value_317 = _roots.keep(_Vector([value_316], 1))
                                    local_t2p_l1740_c799d710c8_317 = _roots.bind(_Cell(value_317))
                                value_319 = _roots.keep(local_t2p_l1740_c799d710c8_317)
                                value_320 = value_319
                            value_321 = _Cell(value_320)
                            _stmt_stack[-1].append(value_321)
                            value_322 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_273, value_321)
                            _stmt_stack[-1].append(value_322)
                            value_323 = _Cell(value_322)
                            _stmt_stack[-1].append(value_323)
                            value_324 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_269, value_323)
                        _stmt_stack.append([])
                        try:
                            value_325 = local_t2p_l1735_548abfbf50_266
                            value_326 = _Cell(value_325)
                            _stmt_stack[-1].append(value_326)
                            value_327 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185")
                            _stmt_stack[-1].append(value_327)
                            value_328 = _Cell("addConstant")
                            _stmt_stack[-1].append(value_328)
                            value_329 = _Cell(2.0)
                            _stmt_stack[-1].append(value_329)
                            value_330 = _Cell("function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}")
                            _stmt_stack[-1].append(value_330)
                            value_331 = _Cell(True)
                            _stmt_stack[-1].append(value_331)
                            value_332 = _Cell(True)
                            _stmt_stack[-1].append(value_332)
                            def value_333():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_333()
                                return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                            value_334 = _roots.keep(value_333())
                            value_335 = _Cell(value_334)
                            _stmt_stack[-1].append(value_335)
                            value_336 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_327, value_328, value_329, value_330, value_331, value_332, value_335)
                            _stmt_stack[-1].append(value_336)
                            value_337 = _Cell(value_336)
                            _stmt_stack[-1].append(value_337)
                            value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_338)
                            value_339 = _Cell(value_338)
                            _stmt_stack[-1].append(value_339)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_340 = local_t2p_l1716_01c8f5e0f8_4.get()
                                    _stmt_stack[-1].append(value_340)
                                    value_341 = _Cell(value_340)
                                    _stmt_stack[-1].append(value_341)
                                    value_342 = local_t2p_l1734_7752b93034_262
                                    value_343 = _Cell(value_342)
                                    _stmt_stack[-1].append(value_343)
                                    value_344 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_343)
                                    _stmt_stack[-1].append(value_344)
                                    value_345 = _Cell(value_344)
                                    _stmt_stack[-1].append(value_345)
                                    value_346 = _roots.keep(_Vector([value_341, value_345], 2))
                                    local_t2p_l1741_52cb2ec999_346 = _roots.bind(_Cell(value_346))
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
                                value_348 = _roots.keep(local_t2p_l1741_52cb2ec999_346)
                                value_349 = value_348
                            value_350 = _Cell(value_349)
                            _stmt_stack[-1].append(value_350)
                            value_351 = _Cell("addConstant")
                            _stmt_stack[-1].append(value_351)
                            value_352 = _Cell(True)
                            _stmt_stack[-1].append(value_352)
                            value_353 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_337, value_339, value_350, value_351, value_352)
                            _stmt_stack[-1].append(value_353)
                            value_354 = _Cell(value_353)
                            _stmt_stack[-1].append(value_354)
                            value_355 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_326, value_354)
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
                            with _roots.heap.scope_context:
                                try:
                                    value_356 = local_t2p_l1715_87f095d5a5_3.get()
                                    local_t2p_l1742_86d2310fff_356 = value_356
                                    _roots.scopes[-1].append(local_t2p_l1742_86d2310fff_356)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_358 = local_t2p_l1742_86d2310fff_356
                                    value_359 = _Cell(value_358)
                                    _stmt_stack[-1].append(value_359)
                                    value_360 = "write"
                                    value_361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_360,))
                                    _stmt_stack[-1].append(value_361)
                                    value_362 = _Cell(value_361)
                                    _stmt_stack[-1].append(value_362)
                                    value_363 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_359, value_362)
                                    _stmt_stack[-1].append(value_363)
                                    local_t2p_l1743_be3afb5a83_363 = value_363
                                    _roots.scopes[-1].append(local_t2p_l1743_be3afb5a83_363)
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
                                    value_365 = local_t2p_l1742_86d2310fff_356
                                    value_366 = _Cell(value_365)
                                    _stmt_stack[-1].append(value_366)
                                    value_367 = local_t2p_l1743_be3afb5a83_363
                                    value_368 = _Cell(value_367)
                                    _stmt_stack[-1].append(value_368)
                                    value_369 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_366, value_368)
                                    _stmt_stack[-1].append(value_369)
                                    local_t2p_l1744_8831f91762_369 = value_369
                                    _roots.scopes[-1].append(local_t2p_l1744_8831f91762_369)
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
                                value_371 = local_t2p_l1744_8831f91762_369
                                value_372 = _Cell(value_371)
                                _stmt_stack[-1].append(value_372)
                                value_373 = local_t2p_l1742_86d2310fff_356
                                value_374 = _Cell(value_373)
                                _stmt_stack[-1].append(value_374)
                                value_375 = local_t2p_l1743_be3afb5a83_363
                                value_376 = _Cell(value_375)
                                _stmt_stack[-1].append(value_376)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_377 = "if (!"
                                        value_378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_377,))
                                        _stmt_stack[-1].append(value_378)
                                        value_379 = _Cell(value_378)
                                        _stmt_stack[-1].append(value_379)
                                        value_380 = local_t2p_l1735_548abfbf50_266
                                        value_381 = _Cell(value_380)
                                        _stmt_stack[-1].append(value_381)
                                        value_382 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_381)
                                        _stmt_stack[-1].append(value_382)
                                        value_383 = _Cell(value_382)
                                        _stmt_stack[-1].append(value_383)
                                        value_384 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_383)
                                        _stmt_stack[-1].append(value_384)
                                        value_385 = _Cell(value_384)
                                        _stmt_stack[-1].append(value_385)
                                        value_386 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_379, value_385)
                                        _stmt_stack[-1].append(value_386)
                                        value_387 = _Cell(value_386)
                                        _stmt_stack[-1].append(value_387)
                                        value_388 = ".has("
                                        value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_388,))
                                        _stmt_stack[-1].append(value_389)
                                        value_390 = _Cell(value_389)
                                        _stmt_stack[-1].append(value_390)
                                        value_391 = local_t2p_l1718_b778939fb9_6.get()
                                        _stmt_stack[-1].append(value_391)
                                        value_392 = _Cell(value_391)
                                        _stmt_stack[-1].append(value_392)
                                        value_393 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_392)
                                        _stmt_stack[-1].append(value_393)
                                        value_394 = _Cell(value_393)
                                        _stmt_stack[-1].append(value_394)
                                        value_395 = ")) return INVALID;"
                                        value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_395,))
                                        _stmt_stack[-1].append(value_396)
                                        value_397 = _Cell(value_396)
                                        _stmt_stack[-1].append(value_397)
                                        value_398 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_394, value_397)
                                        _stmt_stack[-1].append(value_398)
                                        value_399 = _Cell(value_398)
                                        _stmt_stack[-1].append(value_399)
                                        value_400 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_390, value_399)
                                        _stmt_stack[-1].append(value_400)
                                        value_401 = _Cell(value_400)
                                        _stmt_stack[-1].append(value_401)
                                        value_402 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_387, value_401)
                                        _stmt_stack[-1].append(value_402)
                                        value_403 = _Cell(value_402)
                                        _stmt_stack[-1].append(value_403)
                                        value_404 = _roots.keep(_Vector([value_403], 1))
                                        local_t2p_l1745_aac493346b_404 = _roots.bind(_Cell(value_404))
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
                                    value_406 = _roots.keep(local_t2p_l1745_aac493346b_404)
                                    value_407 = value_406
                                value_408 = _Cell(value_407)
                                _stmt_stack[-1].append(value_408)
                                value_409 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_372, value_374, value_376, value_408)
                                _stmt_stack[-1].append(value_409)
                                value_410 = value_409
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
                            value_411 = local_t2p_l1718_b778939fb9_6.get()
                            _stmt_stack[-1].append(value_411)
                            raise _Return(value_411)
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_412 = local_t2p_l1722_6f7e1af8a8_22.get()
                _stmt_stack[-1].append(value_412)
                value_413 = _Cell(value_412)
                _stmt_stack[-1].append(value_413)
                value_414 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_414)
                value_415 = _Cell("newVar")
                _stmt_stack[-1].append(value_415)
                value_416 = _Cell(1.0)
                _stmt_stack[-1].append(value_416)
                value_417 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_417)
                value_418 = _Cell(True)
                _stmt_stack[-1].append(value_418)
                value_419 = _Cell(True)
                _stmt_stack[-1].append(value_419)
                def value_420():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_420()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_421 = _roots.keep(value_420())
                value_422 = _Cell(value_421)
                _stmt_stack[-1].append(value_422)
                value_423 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_414, value_415, value_416, value_417, value_418, value_419, value_422)
                _stmt_stack[-1].append(value_423)
                value_424 = _Cell(value_423)
                _stmt_stack[-1].append(value_424)
                value_425 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_425)
                value_426 = _Cell(value_425)
                _stmt_stack[-1].append(value_426)
                with _roots.heap.scope_context:
                    try:
                        value_427 = local_t2p_l1716_01c8f5e0f8_4.get()
                        value_428 = _Cell(value_427)
                        value_429 = _Vector([value_428], 1)
                        local_t2p_l1746_0f8e5d6a4a_429 = _roots.bind(_Cell(value_429))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_431 = _roots.keep(local_t2p_l1746_0f8e5d6a4a_429)
                    value_432 = value_431
                value_433 = _Cell(value_432)
                _stmt_stack[-1].append(value_433)
                value_434 = _Cell("newVar")
                _stmt_stack[-1].append(value_434)
                value_435 = _Cell(True)
                _stmt_stack[-1].append(value_435)
                value_436 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_424, value_426, value_433, value_434, value_435)
                _stmt_stack[-1].append(value_436)
                value_437 = _Cell(value_436)
                _stmt_stack[-1].append(value_437)
                value_438 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_413, value_437)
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
                with _roots.heap.scope_context:
                    try:
                        value_439 = local_t2p_l1715_87f095d5a5_3.get()
                        local_t2p_l1747_13cc937230_439 = value_439
                        _roots.scopes[-1].append(local_t2p_l1747_13cc937230_439)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_441 = local_t2p_l1747_13cc937230_439
                        value_442 = _Cell(value_441)
                        _stmt_stack[-1].append(value_442)
                        value_443 = "write"
                        value_444 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_443,))
                        _stmt_stack[-1].append(value_444)
                        value_445 = _Cell(value_444)
                        _stmt_stack[-1].append(value_445)
                        value_446 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_442, value_445)
                        _stmt_stack[-1].append(value_446)
                        local_t2p_l1748_bf64237973_446 = value_446
                        _roots.scopes[-1].append(local_t2p_l1748_bf64237973_446)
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
                        value_448 = local_t2p_l1747_13cc937230_439
                        value_449 = _Cell(value_448)
                        _stmt_stack[-1].append(value_449)
                        value_450 = local_t2p_l1748_bf64237973_446
                        value_451 = _Cell(value_450)
                        _stmt_stack[-1].append(value_451)
                        value_452 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_449, value_451)
                        _stmt_stack[-1].append(value_452)
                        local_t2p_l1749_56fde570e9_452 = value_452
                        _roots.scopes[-1].append(local_t2p_l1749_56fde570e9_452)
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
                    value_454 = local_t2p_l1749_56fde570e9_452
                    value_455 = _Cell(value_454)
                    _stmt_stack[-1].append(value_455)
                    value_456 = local_t2p_l1747_13cc937230_439
                    value_457 = _Cell(value_456)
                    _stmt_stack[-1].append(value_457)
                    value_458 = local_t2p_l1748_bf64237973_446
                    value_459 = _Cell(value_458)
                    _stmt_stack[-1].append(value_459)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_460 = "let "
                            value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_460,))
                            _stmt_stack[-1].append(value_461)
                            value_462 = _Cell(value_461)
                            _stmt_stack[-1].append(value_462)
                            value_463 = local_t2p_l1722_6f7e1af8a8_22.get()
                            _stmt_stack[-1].append(value_463)
                            value_464 = _Cell(value_463)
                            _stmt_stack[-1].append(value_464)
                            value_465 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_464)
                            _stmt_stack[-1].append(value_465)
                            value_466 = _Cell(value_465)
                            _stmt_stack[-1].append(value_466)
                            value_467 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_466)
                            _stmt_stack[-1].append(value_467)
                            value_468 = _Cell(value_467)
                            _stmt_stack[-1].append(value_468)
                            value_469 = ";"
                            value_470 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_469,))
                            _stmt_stack[-1].append(value_470)
                            value_471 = _Cell(value_470)
                            _stmt_stack[-1].append(value_471)
                            value_472 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_468, value_471)
                            _stmt_stack[-1].append(value_472)
                            value_473 = _Cell(value_472)
                            _stmt_stack[-1].append(value_473)
                            value_474 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_462, value_473)
                            _stmt_stack[-1].append(value_474)
                            value_475 = _Cell(value_474)
                            _stmt_stack[-1].append(value_475)
                            value_476 = _roots.keep(_Vector([value_475], 1))
                            local_t2p_l1750_e488db930d_476 = _roots.bind(_Cell(value_476))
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
                        value_478 = _roots.keep(local_t2p_l1750_e488db930d_476)
                        value_479 = value_478
                    value_480 = _Cell(value_479)
                    _stmt_stack[-1].append(value_480)
                    value_481 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_455, value_457, value_459, value_480)
                    _stmt_stack[-1].append(value_481)
                    value_482 = value_481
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_483 = _Cell("i")
                        _stmt_stack[-1].append(value_483)
                        value_484 = _Cell(True)
                        _stmt_stack[-1].append(value_484)
                        value_485 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_483, value_484)
                        _stmt_stack[-1].append(value_485)
                        local_t2p_l1751_5e65aafe8c_485 = _roots.bind(_Cell(value_485))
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
                        value_487 = local_t2p_l1751_5e65aafe8c_485.get()
                        _stmt_stack[-1].append(value_487)
                        value_488 = _Cell(value_487)
                        _stmt_stack[-1].append(value_488)
                        value_489 = 0.0
                        value_490 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_489,))
                        _stmt_stack[-1].append(value_490)
                        value_491 = _Cell(value_490)
                        _stmt_stack[-1].append(value_491)
                        value_492 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_488, value_491)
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
                        value_493 = local_t2p_l1751_5e65aafe8c_485.get()
                        _stmt_stack[-1].append(value_493)
                        value_494 = _Cell(value_493)
                        _stmt_stack[-1].append(value_494)
                        value_495 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_494)
                        _stmt_stack[-1].append(value_495)
                        local_t2p_l1751_5e65aafe8c_485.value = value_495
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
                    with _roots.heap.statement_context:
                        while True:
                            _stmt_stack.append([])
                            try:
                                value_496 = local_t2p_l1751_5e65aafe8c_485.get()
                                _stmt_stack[-1].append(value_496)
                                value_497 = _Cell(value_496)
                                _stmt_stack[-1].append(value_497)
                                value_498 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_497)
                                _stmt_stack[-1].append(value_498)
                                value_499 = _Cell(value_498)
                                _stmt_stack[-1].append(value_499)
                                value_500 = local_t2p_l1720_a205effc23_14
                                value_501 = _Cell(value_500)
                                _stmt_stack[-1].append(value_501)
                                value_502 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_501)
                                _stmt_stack[-1].append(value_502)
                                value_503 = _Cell(value_502)
                                _stmt_stack[-1].append(value_503)
                                value_504 = _Cell("length")
                                _stmt_stack[-1].append(value_504)
                                value_505 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_503, value_504)
                                _stmt_stack[-1].append(value_505)
                                value_506 = _Cell(value_505)
                                _stmt_stack[-1].append(value_506)
                                value_507 = _Cell("Lt")
                                _stmt_stack[-1].append(value_507)
                                value_508 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_499, value_506, value_507)
                                value_509 = value_508
                                value_510 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_509,))
                                _stmt_stack[-1].append(value_510)
                                value_511 = _Cell(value_510)
                                _stmt_stack[-1].append(value_511)
                                value_512 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_511)
                                value_513 = value_512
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
                            if not value_513:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_514 = _Cell("opt")
                                        _stmt_stack[-1].append(value_514)
                                        value_515 = _Cell(False)
                                        _stmt_stack[-1].append(value_515)
                                        value_516 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_514, value_515)
                                        _stmt_stack[-1].append(value_516)
                                        local_t2p_l1752_a379a55461_516 = _roots.bind(_Cell(value_516))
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
                                        value_518 = local_t2p_l1752_a379a55461_516.get()
                                        _stmt_stack[-1].append(value_518)
                                        value_519 = _Cell(value_518)
                                        _stmt_stack[-1].append(value_519)
                                        value_520 = local_t2p_l1720_a205effc23_14
                                        value_521 = _Cell(value_520)
                                        _stmt_stack[-1].append(value_521)
                                        value_522 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_521)
                                        _stmt_stack[-1].append(value_522)
                                        value_523 = _Cell(value_522)
                                        _stmt_stack[-1].append(value_523)
                                        value_524 = local_t2p_l1751_5e65aafe8c_485.get()
                                        _stmt_stack[-1].append(value_524)
                                        value_525 = _Cell(value_524)
                                        _stmt_stack[-1].append(value_525)
                                        value_526 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_525)
                                        _stmt_stack[-1].append(value_526)
                                        value_527 = _Cell(value_526)
                                        _stmt_stack[-1].append(value_527)
                                        value_528 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_523, value_527)
                                        _stmt_stack[-1].append(value_528)
                                        value_529 = _Cell(value_528)
                                        _stmt_stack[-1].append(value_529)
                                        value_530 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_519, value_529)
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
                                    with _roots.heap.statement_context:
                                        value_531 = local_t2p_l1751_5e65aafe8c_485.get()
                                        _stmt_stack[-1].append(value_531)
                                        value_532 = _Cell(value_531)
                                        _stmt_stack[-1].append(value_532)
                                        value_533 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_532)
                                        _stmt_stack[-1].append(value_533)
                                        value_534 = _Cell(value_533)
                                        _stmt_stack[-1].append(value_534)
                                        value_535 = 0.0
                                        value_536 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_535,))
                                        _stmt_stack[-1].append(value_536)
                                        value_537 = _Cell(value_536)
                                        _stmt_stack[-1].append(value_537)
                                        value_538 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_534, value_537)
                                        value_539 = value_538
                                        value_540 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_539,))
                                        _stmt_stack[-1].append(value_540)
                                        value_541 = _Cell(value_540)
                                        _stmt_stack[-1].append(value_541)
                                        value_542 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_541)
                                        if value_542:
                                            def value_543():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_544 = local_t2p_l1715_87f095d5a5_3.get()
                                                            local_t2p_l1753_86c471d44f_544 = value_544
                                                            _roots.scopes[-1].append(local_t2p_l1753_86c471d44f_544)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_546 = local_t2p_l1753_86c471d44f_544
                                                            value_547 = _Cell(value_546)
                                                            _stmt_stack[-1].append(value_547)
                                                            value_548 = "write"
                                                            value_549 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_548,))
                                                            _stmt_stack[-1].append(value_549)
                                                            value_550 = _Cell(value_549)
                                                            _stmt_stack[-1].append(value_550)
                                                            value_551 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_547, value_550)
                                                            _stmt_stack[-1].append(value_551)
                                                            local_t2p_l1754_c6fa8987d4_551 = value_551
                                                            _roots.scopes[-1].append(local_t2p_l1754_c6fa8987d4_551)
                                                        with _roots.heap.statement_context:
                                                            value_553 = local_t2p_l1753_86c471d44f_544
                                                            value_554 = _Cell(value_553)
                                                            _stmt_stack[-1].append(value_554)
                                                            value_555 = local_t2p_l1754_c6fa8987d4_551
                                                            value_556 = _Cell(value_555)
                                                            _stmt_stack[-1].append(value_556)
                                                            value_557 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_554, value_556)
                                                            _stmt_stack[-1].append(value_557)
                                                            local_t2p_l1755_fd2098fd46_557 = value_557
                                                            _roots.scopes[-1].append(local_t2p_l1755_fd2098fd46_557)
                                                        value_559 = local_t2p_l1755_fd2098fd46_557
                                                        value_560 = _Cell(value_559)
                                                        _stmt_stack[-1].append(value_560)
                                                        value_561 = local_t2p_l1753_86c471d44f_544
                                                        value_562 = _Cell(value_561)
                                                        _stmt_stack[-1].append(value_562)
                                                        value_563 = local_t2p_l1754_c6fa8987d4_551
                                                        value_564 = _Cell(value_563)
                                                        _stmt_stack[-1].append(value_564)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_565 = ""
                                                                value_566 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_565,))
                                                                _stmt_stack[-1].append(value_566)
                                                                value_567 = _Cell(value_566)
                                                                _stmt_stack[-1].append(value_567)
                                                                value_568 = local_t2p_l1722_6f7e1af8a8_22.get()
                                                                _stmt_stack[-1].append(value_568)
                                                                value_569 = _Cell(value_568)
                                                                _stmt_stack[-1].append(value_569)
                                                                value_570 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_569)
                                                                _stmt_stack[-1].append(value_570)
                                                                value_571 = _Cell(value_570)
                                                                _stmt_stack[-1].append(value_571)
                                                                value_572 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_571)
                                                                _stmt_stack[-1].append(value_572)
                                                                value_573 = _Cell(value_572)
                                                                _stmt_stack[-1].append(value_573)
                                                                value_574 = " = (() => {"
                                                                value_575 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_574,))
                                                                _stmt_stack[-1].append(value_575)
                                                                value_576 = _Cell(value_575)
                                                                _stmt_stack[-1].append(value_576)
                                                                value_577 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_573, value_576)
                                                                _stmt_stack[-1].append(value_577)
                                                                value_578 = _Cell(value_577)
                                                                _stmt_stack[-1].append(value_578)
                                                                value_579 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_567, value_578)
                                                                _stmt_stack[-1].append(value_579)
                                                                value_580 = _Cell(value_579)
                                                                _stmt_stack[-1].append(value_580)
                                                                value_581 = _roots.keep(_Vector([value_580], 1))
                                                                local_t2p_l1756_25fbec2ec3_581 = _roots.bind(_Cell(value_581))
                                                            value_583 = _roots.keep(local_t2p_l1756_25fbec2ec3_581)
                                                            value_584 = value_583
                                                        value_585 = _Cell(value_584)
                                                        _stmt_stack[-1].append(value_585)
                                                        value_586 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_560, value_562, value_564, value_585)
                                                        _stmt_stack[-1].append(value_586)
                                                        value_587 = value_586
                                            value_543()
                                        else:
                                            def value_588():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_589 = local_t2p_l1715_87f095d5a5_3.get()
                                                            local_t2p_l1757_1d9acc1885_589 = value_589
                                                            _roots.scopes[-1].append(local_t2p_l1757_1d9acc1885_589)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_591 = local_t2p_l1757_1d9acc1885_589
                                                            value_592 = _Cell(value_591)
                                                            _stmt_stack[-1].append(value_592)
                                                            value_593 = "write"
                                                            value_594 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_593,))
                                                            _stmt_stack[-1].append(value_594)
                                                            value_595 = _Cell(value_594)
                                                            _stmt_stack[-1].append(value_595)
                                                            value_596 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_592, value_595)
                                                            _stmt_stack[-1].append(value_596)
                                                            local_t2p_l1758_fe53652931_596 = value_596
                                                            _roots.scopes[-1].append(local_t2p_l1758_fe53652931_596)
                                                        with _roots.heap.statement_context:
                                                            value_598 = local_t2p_l1757_1d9acc1885_589
                                                            value_599 = _Cell(value_598)
                                                            _stmt_stack[-1].append(value_599)
                                                            value_600 = local_t2p_l1758_fe53652931_596
                                                            value_601 = _Cell(value_600)
                                                            _stmt_stack[-1].append(value_601)
                                                            value_602 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_599, value_601)
                                                            _stmt_stack[-1].append(value_602)
                                                            local_t2p_l1759_d77ab98d2b_602 = value_602
                                                            _roots.scopes[-1].append(local_t2p_l1759_d77ab98d2b_602)
                                                        value_604 = local_t2p_l1759_d77ab98d2b_602
                                                        value_605 = _Cell(value_604)
                                                        _stmt_stack[-1].append(value_605)
                                                        value_606 = local_t2p_l1757_1d9acc1885_589
                                                        value_607 = _Cell(value_606)
                                                        _stmt_stack[-1].append(value_607)
                                                        value_608 = local_t2p_l1758_fe53652931_596
                                                        value_609 = _Cell(value_608)
                                                        _stmt_stack[-1].append(value_609)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_610 = "if ("
                                                                value_611 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_610,))
                                                                _stmt_stack[-1].append(value_611)
                                                                value_612 = _Cell(value_611)
                                                                _stmt_stack[-1].append(value_612)
                                                                value_613 = local_t2p_l1722_6f7e1af8a8_22.get()
                                                                _stmt_stack[-1].append(value_613)
                                                                value_614 = _Cell(value_613)
                                                                _stmt_stack[-1].append(value_614)
                                                                value_615 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_614)
                                                                _stmt_stack[-1].append(value_615)
                                                                value_616 = _Cell(value_615)
                                                                _stmt_stack[-1].append(value_616)
                                                                value_617 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_616)
                                                                _stmt_stack[-1].append(value_617)
                                                                value_618 = _Cell(value_617)
                                                                _stmt_stack[-1].append(value_618)
                                                                value_619 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_612, value_618)
                                                                _stmt_stack[-1].append(value_619)
                                                                value_620 = _Cell(value_619)
                                                                _stmt_stack[-1].append(value_620)
                                                                value_621 = " === INVALID) "
                                                                value_622 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_621,))
                                                                _stmt_stack[-1].append(value_622)
                                                                value_623 = _Cell(value_622)
                                                                _stmt_stack[-1].append(value_623)
                                                                value_624 = local_t2p_l1722_6f7e1af8a8_22.get()
                                                                _stmt_stack[-1].append(value_624)
                                                                value_625 = _Cell(value_624)
                                                                _stmt_stack[-1].append(value_625)
                                                                value_626 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_625)
                                                                _stmt_stack[-1].append(value_626)
                                                                value_627 = _Cell(value_626)
                                                                _stmt_stack[-1].append(value_627)
                                                                value_628 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_627)
                                                                _stmt_stack[-1].append(value_628)
                                                                value_629 = _Cell(value_628)
                                                                _stmt_stack[-1].append(value_629)
                                                                value_630 = " = (() => {"
                                                                value_631 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_630,))
                                                                _stmt_stack[-1].append(value_631)
                                                                value_632 = _Cell(value_631)
                                                                _stmt_stack[-1].append(value_632)
                                                                value_633 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_629, value_632)
                                                                _stmt_stack[-1].append(value_633)
                                                                value_634 = _Cell(value_633)
                                                                _stmt_stack[-1].append(value_634)
                                                                value_635 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_623, value_634)
                                                                _stmt_stack[-1].append(value_635)
                                                                value_636 = _Cell(value_635)
                                                                _stmt_stack[-1].append(value_636)
                                                                value_637 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_620, value_636)
                                                                _stmt_stack[-1].append(value_637)
                                                                value_638 = _Cell(value_637)
                                                                _stmt_stack[-1].append(value_638)
                                                                value_639 = _roots.keep(_Vector([value_638], 1))
                                                                local_t2p_l1760_a56754c5c5_639 = _roots.bind(_Cell(value_639))
                                                            value_641 = _roots.keep(local_t2p_l1760_a56754c5c5_639)
                                                            value_642 = value_641
                                                        value_643 = _Cell(value_642)
                                                        _stmt_stack[-1].append(value_643)
                                                        value_644 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_605, value_607, value_609, value_643)
                                                        _stmt_stack[-1].append(value_644)
                                                        value_645 = value_644
                                            value_588()
                                    with _roots.heap.statement_context:
                                        def value_646():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_647 = local_t2p_l1715_87f095d5a5_3.get()
                                                    local_t2p_l1761_226bbb179e_647 = value_647
                                                    _roots.scopes[-1].append(local_t2p_l1761_226bbb179e_647)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_649 = local_t2p_l1761_226bbb179e_647
                                                    value_650 = _Cell(value_649)
                                                    _stmt_stack[-1].append(value_650)
                                                    value_651 = "indented"
                                                    value_652 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_651,))
                                                    _stmt_stack[-1].append(value_652)
                                                    value_653 = _Cell(value_652)
                                                    _stmt_stack[-1].append(value_653)
                                                    value_654 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_650, value_653)
                                                    _stmt_stack[-1].append(value_654)
                                                    local_t2p_l1762_7b5c061821_654 = value_654
                                                    _roots.scopes[-1].append(local_t2p_l1762_7b5c061821_654)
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
                                                    value_656 = local_t2p_l1761_226bbb179e_647
                                                    value_657 = _Cell(value_656)
                                                    _stmt_stack[-1].append(value_657)
                                                    value_658 = local_t2p_l1762_7b5c061821_654
                                                    value_659 = _Cell(value_658)
                                                    _stmt_stack[-1].append(value_659)
                                                    value_660 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_657, value_659)
                                                    _stmt_stack[-1].append(value_660)
                                                    local_t2p_l1763_196a0fa073_660 = value_660
                                                    _roots.scopes[-1].append(local_t2p_l1763_196a0fa073_660)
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
                                                value_662 = local_t2p_l1763_196a0fa073_660
                                                value_663 = _Cell(value_662)
                                                _stmt_stack[-1].append(value_663)
                                                value_664 = local_t2p_l1761_226bbb179e_647
                                                value_665 = _Cell(value_664)
                                                _stmt_stack[-1].append(value_665)
                                                value_666 = local_t2p_l1762_7b5c061821_654
                                                value_667 = _Cell(value_666)
                                                _stmt_stack[-1].append(value_667)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_668 = _Cell("")
                                                        _stmt_stack[-1].append(value_668)
                                                        value_669 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_669)
                                                        value_670 = _Cell("(d) => {\n            // Generate check inside IIFE - returns INVALID on failure\n            const branchOutput = generateCheck(d, ctx, opt, accessor);\n            d.write(`return ${branchOutput};`);\n        }")
                                                        _stmt_stack[-1].append(value_670)
                                                        value_671 = _Cell(False)
                                                        _stmt_stack[-1].append(value_671)
                                                        value_672 = _Cell(True)
                                                        _stmt_stack[-1].append(value_672)
                                                        value_673 = local_t2p_l1716_01c8f5e0f8_4.get()
                                                        _stmt_stack[-1].append(value_673)
                                                        value_674 = _Cell(value_673)
                                                        _stmt_stack[-1].append(value_674)
                                                        value_675 = local_t2p_l1718_b778939fb9_6.get()
                                                        _stmt_stack[-1].append(value_675)
                                                        value_676 = _Cell(value_675)
                                                        _stmt_stack[-1].append(value_676)
                                                        value_677 = local_t2p_l1752_a379a55461_516.get()
                                                        _stmt_stack[-1].append(value_677)
                                                        value_678 = _Cell(value_677)
                                                        _stmt_stack[-1].append(value_678)
                                                        def value_679(capture0, capture1, capture2):
                                                            def invoke(argument3, argument4, argument5, argument6):
                                                                return unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_c4b1939a8e(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                            def clone():
                                                                value_680 = capture0.get()
                                                                value_681 = _storage._copy_e18b50ad06c684(value_680, True)
                                                                value_682 = _Cell(value_681)
                                                                value_683 = capture1.get()
                                                                value_684 = _storage._copy_e18b50ad06c684(value_683, True)
                                                                value_685 = _Cell(value_684)
                                                                value_686 = capture2.get()
                                                                value_687 = _Cell(value_686)
                                                                return value_679(value_682, value_685, value_687)
                                                            return _Function(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_c4b1939a8e, invoke, clone, state._function_code(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_c4b1939a8e), (state, capture0, capture1, capture2,))
                                                        value_688 = _roots.keep(value_679(value_674, value_676, value_678))
                                                        value_689 = _Cell(value_688)
                                                        _stmt_stack[-1].append(value_689)
                                                        value_690 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_668, value_669, value_670, value_671, value_672, value_689)
                                                        _stmt_stack[-1].append(value_690)
                                                        value_691 = _Cell(value_690)
                                                        _stmt_stack[-1].append(value_691)
                                                        value_692 = _roots.keep(_Vector([value_691], 1))
                                                        local_t2p_l1764_761977bbe0_692 = _roots.bind(_Cell(value_692))
                                                    value_694 = _roots.keep(local_t2p_l1764_761977bbe0_692)
                                                    value_695 = value_694
                                                value_696 = _Cell(value_695)
                                                _stmt_stack[-1].append(value_696)
                                                value_697 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_663, value_665, value_667, value_696)
                                                _stmt_stack[-1].append(value_697)
                                                value_698 = value_697
                                            return value_698
                                        value_699 = _roots.keep(value_646())
                                    with _roots.heap.statement_context:
                                        def value_700():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_701 = local_t2p_l1715_87f095d5a5_3.get()
                                                    local_t2p_l1765_66a86edfd2_701 = value_701
                                                    _roots.scopes[-1].append(local_t2p_l1765_66a86edfd2_701)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_703 = local_t2p_l1765_66a86edfd2_701
                                                    value_704 = _Cell(value_703)
                                                    _stmt_stack[-1].append(value_704)
                                                    value_705 = "write"
                                                    value_706 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_705,))
                                                    _stmt_stack[-1].append(value_706)
                                                    value_707 = _Cell(value_706)
                                                    _stmt_stack[-1].append(value_707)
                                                    value_708 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_704, value_707)
                                                    _stmt_stack[-1].append(value_708)
                                                    local_t2p_l1766_b803a03842_708 = value_708
                                                    _roots.scopes[-1].append(local_t2p_l1766_b803a03842_708)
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
                                                    value_710 = local_t2p_l1765_66a86edfd2_701
                                                    value_711 = _Cell(value_710)
                                                    _stmt_stack[-1].append(value_711)
                                                    value_712 = local_t2p_l1766_b803a03842_708
                                                    value_713 = _Cell(value_712)
                                                    _stmt_stack[-1].append(value_713)
                                                    value_714 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_711, value_713)
                                                    _stmt_stack[-1].append(value_714)
                                                    local_t2p_l1767_da81caf929_714 = value_714
                                                    _roots.scopes[-1].append(local_t2p_l1767_da81caf929_714)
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
                                                value_716 = local_t2p_l1767_da81caf929_714
                                                value_717 = _Cell(value_716)
                                                _stmt_stack[-1].append(value_717)
                                                value_718 = local_t2p_l1765_66a86edfd2_701
                                                value_719 = _Cell(value_718)
                                                _stmt_stack[-1].append(value_719)
                                                value_720 = local_t2p_l1766_b803a03842_708
                                                value_721 = _Cell(value_720)
                                                _stmt_stack[-1].append(value_721)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_722 = "})();"
                                                        value_723 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_722,))
                                                        value_724 = _Cell(value_723)
                                                        value_725 = _Vector([value_724], 1)
                                                        local_t2p_l1768_42c9df9c34_725 = _roots.bind(_Cell(value_725))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_727 = _roots.keep(local_t2p_l1768_42c9df9c34_725)
                                                    value_728 = value_727
                                                value_729 = _Cell(value_728)
                                                _stmt_stack[-1].append(value_729)
                                                value_730 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_717, value_719, value_721, value_729)
                                                _stmt_stack[-1].append(value_730)
                                                value_731 = value_730
                                            return value_731
                                        value_732 = _roots.keep(value_700())
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_733 = local_t2p_l1751_5e65aafe8c_485.get()
                                    _stmt_stack[-1].append(value_733)
                                    value_734 = _Cell(value_733)
                                    _stmt_stack[-1].append(value_734)
                                    value_735 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_734)
                                    _stmt_stack[-1].append(value_735)
                                    local_t2p_l1751_5e65aafe8c_485.value = value_735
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
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_736 = local_t2p_l1751_5e65aafe8c_485.get()
                                            _stmt_stack[-1].append(value_736)
                                            value_737 = _Cell(value_736)
                                            _stmt_stack[-1].append(value_737)
                                            value_738 = _Cell("i")
                                            _stmt_stack[-1].append(value_738)
                                            value_739 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_737, value_738)
                                            _stmt_stack[-1].append(value_739)
                                            value_740 = _Cell(value_739)
                                            _stmt_stack[-1].append(value_740)
                                            value_741 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_740)
                                            _stmt_stack[-1].append(value_741)
                                            local_t2p_l1769_49d1eccc2f_741 = value_741
                                            _roots.scopes[-1].append(local_t2p_l1769_49d1eccc2f_741)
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
                                            value_743 = local_t2p_l1769_49d1eccc2f_741
                                            value_744 = _Cell(value_743)
                                            _stmt_stack[-1].append(value_744)
                                            value_745 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_745)
                                            value_746 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_744, value_745)
                                            _stmt_stack[-1].append(value_746)
                                            local_t2p_l1770_1bbe12fe52_746 = value_746
                                            _roots.scopes[-1].append(local_t2p_l1770_1bbe12fe52_746)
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
                                            value_748 = local_t2p_l1751_5e65aafe8c_485.get()
                                            _stmt_stack[-1].append(value_748)
                                            value_749 = _Cell(value_748)
                                            _stmt_stack[-1].append(value_749)
                                            value_750 = local_t2p_l1770_1bbe12fe52_746
                                            value_751 = _Cell(value_750)
                                            _stmt_stack[-1].append(value_751)
                                            value_752 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_749, value_751)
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
                                        value_753 = local_t2p_l1769_49d1eccc2f_741
                                        value_754 = value_753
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
                            except _Continue:
                                continue
                            except _Break:
                                break
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_755 = local_t2p_l1715_87f095d5a5_3.get()
                        local_t2p_l1771_dbf24c329b_755 = value_755
                        _roots.scopes[-1].append(local_t2p_l1771_dbf24c329b_755)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_757 = local_t2p_l1771_dbf24c329b_755
                        value_758 = _Cell(value_757)
                        _stmt_stack[-1].append(value_758)
                        value_759 = "write"
                        value_760 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_759,))
                        _stmt_stack[-1].append(value_760)
                        value_761 = _Cell(value_760)
                        _stmt_stack[-1].append(value_761)
                        value_762 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_758, value_761)
                        _stmt_stack[-1].append(value_762)
                        local_t2p_l1772_72bdba7adb_762 = value_762
                        _roots.scopes[-1].append(local_t2p_l1772_72bdba7adb_762)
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
                        value_764 = local_t2p_l1771_dbf24c329b_755
                        value_765 = _Cell(value_764)
                        _stmt_stack[-1].append(value_765)
                        value_766 = local_t2p_l1772_72bdba7adb_762
                        value_767 = _Cell(value_766)
                        _stmt_stack[-1].append(value_767)
                        value_768 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_765, value_767)
                        _stmt_stack[-1].append(value_768)
                        local_t2p_l1773_d2f56b3abe_768 = value_768
                        _roots.scopes[-1].append(local_t2p_l1773_d2f56b3abe_768)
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
                    value_770 = local_t2p_l1773_d2f56b3abe_768
                    value_771 = _Cell(value_770)
                    _stmt_stack[-1].append(value_771)
                    value_772 = local_t2p_l1771_dbf24c329b_755
                    value_773 = _Cell(value_772)
                    _stmt_stack[-1].append(value_773)
                    value_774 = local_t2p_l1772_72bdba7adb_762
                    value_775 = _Cell(value_774)
                    _stmt_stack[-1].append(value_775)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_776 = "if ("
                            value_777 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_776,))
                            _stmt_stack[-1].append(value_777)
                            value_778 = _Cell(value_777)
                            _stmt_stack[-1].append(value_778)
                            value_779 = local_t2p_l1722_6f7e1af8a8_22.get()
                            _stmt_stack[-1].append(value_779)
                            value_780 = _Cell(value_779)
                            _stmt_stack[-1].append(value_780)
                            value_781 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_780)
                            _stmt_stack[-1].append(value_781)
                            value_782 = _Cell(value_781)
                            _stmt_stack[-1].append(value_782)
                            value_783 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_782)
                            _stmt_stack[-1].append(value_783)
                            value_784 = _Cell(value_783)
                            _stmt_stack[-1].append(value_784)
                            value_785 = " === INVALID) return INVALID;"
                            value_786 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_785,))
                            _stmt_stack[-1].append(value_786)
                            value_787 = _Cell(value_786)
                            _stmt_stack[-1].append(value_787)
                            value_788 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_784, value_787)
                            _stmt_stack[-1].append(value_788)
                            value_789 = _Cell(value_788)
                            _stmt_stack[-1].append(value_789)
                            value_790 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_778, value_789)
                            _stmt_stack[-1].append(value_790)
                            value_791 = _Cell(value_790)
                            _stmt_stack[-1].append(value_791)
                            value_792 = _roots.keep(_Vector([value_791], 1))
                            local_t2p_l1774_3bfeff7585_792 = _roots.bind(_Cell(value_792))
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
                        value_794 = _roots.keep(local_t2p_l1774_3bfeff7585_792)
                        value_795 = value_794
                    value_796 = _Cell(value_795)
                    _stmt_stack[-1].append(value_796)
                    value_797 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_771, value_773, value_775, value_796)
                    _stmt_stack[-1].append(value_797)
                    value_798 = value_797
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
                value_799 = local_t2p_l1722_6f7e1af8a8_22.get()
                _stmt_stack[-1].append(value_799)
                value_800 = _Cell(value_799)
                _stmt_stack[-1].append(value_800)
                value_801 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_800)
                _stmt_stack[-1].append(value_801)
                raise _Return(value_801)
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
                value_802 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_802)
                raise _Return(value_802)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d7850ecb7c = False
def fn____npm_cache_packages_e149b34141797f1bdf_d7850ecb7c(state, local_t2p_l1875_b917b22da8_0, local_t2p_l1876_600a8ef9d1_1, local_t2p_l1877_7db9bedb31_2, local_t2p_l1878_8fe7fe1461_3, local_t2p_l1879_d1454baf46_4, local_t2p_l1880_657ac10569_5, local_t2p_l1881_7b0c7ba553_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d7850ecb7c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7850ecb7c, unit_232313f05355, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_932fa0dc201b, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b33c606c9e38, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7850ecb7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7850ecb7c = True
    with state._heap.frame(state, (local_t2p_l1875_b917b22da8_0, local_t2p_l1876_600a8ef9d1_1, local_t2p_l1877_7db9bedb31_2, local_t2p_l1878_8fe7fe1461_3, local_t2p_l1879_d1454baf46_4, local_t2p_l1880_657ac10569_5, local_t2p_l1881_7b0c7ba553_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("def")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1882_24408d83c1_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1882_24408d83c1_10)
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
                value_12 = _Cell("leftOutput")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1883_7eedaf20ca_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1883_7eedaf20ca_14)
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
                value_16 = _Cell("rightOutput")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1884_e2935acd67_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1884_e2935acd67_18)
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
                value_20 = _Cell("mergeConst")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l1885_76ecdb8310_22 = value_22
                _roots.scopes[-1].append(local_t2p_l1885_76ecdb8310_22)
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
                value_24 = _Cell("mergedVar")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l1886_7ac3c057ab_26 = value_26
                _roots.scopes[-1].append(local_t2p_l1886_7ac3c057ab_26)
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
                value_28 = local_t2p_l1882_24408d83c1_10
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1880_657ac10569_5.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("_zod")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("def")
                _stmt_stack[-1].append(value_35)
                value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_37)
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
                with _roots.heap.scope_context:
                    try:
                        value_39 = local_t2p_l1879_d1454baf46_4.get()
                        local_t2p_l1887_e8d24eeff2_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l1887_e8d24eeff2_39)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_41 = "definite"
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                        local_t2p_l1888_4a70e2bfc5_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l1888_4a70e2bfc5_42)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_44 = False
                            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
                            local_t2p_l1889_15e4a43fb1_45 = value_45
                            _roots.scopes[-1].append(local_t2p_l1889_15e4a43fb1_45)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l1887_e8d24eeff2_39
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l1888_4a70e2bfc5_42
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l1889_15e4a43fb1_45
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(True)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_48, value_50, value_52, value_53)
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
                        value_55 = local_t2p_l1889_15e4a43fb1_45
                        value_56 = value_55
                    value_57 = _roots.keep(value_56)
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
                value_58 = local_t2p_l1883_7eedaf20ca_14
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:11456")
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("compileChild")
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(4.0)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("function compileChild(doc, ctx, schema, accessor, needsValue = true) {\n    const contentLen = doc.content.length;\n    const constantCount = ctx.constants.size;\n    const constantCounter = ctx.constantCounter;\n    const varCounter = ctx.varCounter;\n    try {\n        return generateCheck(doc, ctx, schema, accessor, needsValue);\n    }\n    catch (err) {\n        if (!(err instanceof ZodCompileUnsupportedError) || !err.islandable)\n            throw err;\n        doc.content.length = contentLen;\n        if (ctx.constants.size > constantCount) {\n            const trailing = Array.from(ctx.constants.keys()).slice(constantCount);\n            for (const k of trailing)\n                ctx.constants.delete(k);\n        }\n        ctx.constantCounter = constantCounter;\n        ctx.varCounter = varCounter;\n        return emitRuntimeIsland(doc, ctx, schema, accessor);\n    }\n}")
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(True)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(True)
                _stmt_stack[-1].append(value_65)
                def value_66():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_66()
                    return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396), (state, ))
                value_67 = _roots.keep(value_66())
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_60, value_61, value_62, value_63, value_64, value_65, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l1878_8fe7fe1461_3.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l1879_d1454baf46_4.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l1882_24408d83c1_10
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell("left")
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = local_t2p_l1881_7b0c7ba553_6.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _roots.keep(_Vector([value_74, value_76, value_83, value_85], 4))
                        local_t2p_l1890_ed09ee3299_86 = _roots.bind(_Cell(value_86))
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
                    value_88 = _roots.keep(local_t2p_l1890_ed09ee3299_86)
                    value_89 = value_88
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell("compileChild")
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(True)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_70, value_72, value_90, value_91, value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_59, value_94)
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
                value_96 = local_t2p_l1884_e2935acd67_18
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:11456")
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell("compileChild")
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(4.0)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell("function compileChild(doc, ctx, schema, accessor, needsValue = true) {\n    const contentLen = doc.content.length;\n    const constantCount = ctx.constants.size;\n    const constantCounter = ctx.constantCounter;\n    const varCounter = ctx.varCounter;\n    try {\n        return generateCheck(doc, ctx, schema, accessor, needsValue);\n    }\n    catch (err) {\n        if (!(err instanceof ZodCompileUnsupportedError) || !err.islandable)\n            throw err;\n        doc.content.length = contentLen;\n        if (ctx.constants.size > constantCount) {\n            const trailing = Array.from(ctx.constants.keys()).slice(constantCount);\n            for (const k of trailing)\n                ctx.constants.delete(k);\n        }\n        ctx.constantCounter = constantCounter;\n        ctx.varCounter = varCounter;\n        return emitRuntimeIsland(doc, ctx, schema, accessor);\n    }\n}")
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(True)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(True)
                _stmt_stack[-1].append(value_103)
                def value_104():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_104()
                    return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396), (state, ))
                value_105 = _roots.keep(value_104())
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_98, value_99, value_100, value_101, value_102, value_103, value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_111 = local_t2p_l1878_8fe7fe1461_3.get()
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = local_t2p_l1879_d1454baf46_4.get()
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = local_t2p_l1882_24408d83c1_10
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell("right")
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_118, value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l1881_7b0c7ba553_6.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = _roots.keep(_Vector([value_112, value_114, value_121, value_123], 4))
                        local_t2p_l1891_a5f4bf42ff_124 = _roots.bind(_Cell(value_124))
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
                    value_126 = _roots.keep(local_t2p_l1891_a5f4bf42ff_124)
                    value_127 = value_126
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell("compileChild")
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(True)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_108, value_110, value_128, value_129, value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_97, value_132)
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
                value_134 = local_t2p_l1885_76ecdb8310_22
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185")
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell("addConstant")
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(2.0)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell("function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}")
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(True)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(True)
                _stmt_stack[-1].append(value_141)
                def value_142():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_142()
                    return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                value_143 = _roots.keep(value_142())
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_136, value_137, value_138, value_139, value_140, value_141, value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_149 = local_t2p_l1879_d1454baf46_4.get()
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell("mergeValues")
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell("mergeValues")
                        _stmt_stack[-1].append(value_154)
                        value_155 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_152, value_153, value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = _roots.keep(_Vector([value_150, value_156], 2))
                        local_t2p_l1892_7e834fefd5_157 = _roots.bind(_Cell(value_157))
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
                    value_159 = _roots.keep(local_t2p_l1892_7e834fefd5_157)
                    value_160 = value_159
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell("addConstant")
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell(True)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_146, value_148, value_161, value_162, value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_135, value_165)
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
                value_167 = local_t2p_l1886_7ac3c057ab_26
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell("newVar")
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(1.0)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(True)
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(True)
                _stmt_stack[-1].append(value_174)
                def value_175():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_175()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_176 = _roots.keep(value_175())
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_169, value_170, value_171, value_172, value_173, value_174, value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                with _roots.heap.scope_context:
                    try:
                        value_182 = local_t2p_l1879_d1454baf46_4.get()
                        value_183 = _Cell(value_182)
                        value_184 = _Vector([value_183], 1)
                        local_t2p_l1893_8b144a1ce0_184 = _roots.bind(_Cell(value_184))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_186 = _roots.keep(local_t2p_l1893_8b144a1ce0_184)
                    value_187 = value_186
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell("newVar")
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell(True)
                _stmt_stack[-1].append(value_190)
                value_191 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_179, value_181, value_188, value_189, value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_168, value_192)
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
                with _roots.heap.scope_context:
                    try:
                        value_194 = local_t2p_l1878_8fe7fe1461_3.get()
                        local_t2p_l1894_2c10ac8920_194 = value_194
                        _roots.scopes[-1].append(local_t2p_l1894_2c10ac8920_194)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_196 = local_t2p_l1894_2c10ac8920_194
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = "write"
                        value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_198,))
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_197, value_200)
                        _stmt_stack[-1].append(value_201)
                        local_t2p_l1895_7046e2934f_201 = value_201
                        _roots.scopes[-1].append(local_t2p_l1895_7046e2934f_201)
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
                        value_203 = local_t2p_l1894_2c10ac8920_194
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = local_t2p_l1895_7046e2934f_201
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_204, value_206)
                        _stmt_stack[-1].append(value_207)
                        local_t2p_l1896_d8e19aa529_207 = value_207
                        _roots.scopes[-1].append(local_t2p_l1896_d8e19aa529_207)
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
                    value_209 = local_t2p_l1896_d8e19aa529_207
                    value_210 = _Cell(value_209)
                    _stmt_stack[-1].append(value_210)
                    value_211 = local_t2p_l1894_2c10ac8920_194
                    value_212 = _Cell(value_211)
                    _stmt_stack[-1].append(value_212)
                    value_213 = local_t2p_l1895_7046e2934f_201
                    value_214 = _Cell(value_213)
                    _stmt_stack[-1].append(value_214)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_215 = "const "
                            value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                            _stmt_stack[-1].append(value_216)
                            value_217 = _Cell(value_216)
                            _stmt_stack[-1].append(value_217)
                            value_218 = local_t2p_l1886_7ac3c057ab_26
                            value_219 = _Cell(value_218)
                            _stmt_stack[-1].append(value_219)
                            value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219)
                            _stmt_stack[-1].append(value_220)
                            value_221 = _Cell(value_220)
                            _stmt_stack[-1].append(value_221)
                            value_222 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_221)
                            _stmt_stack[-1].append(value_222)
                            value_223 = _Cell(value_222)
                            _stmt_stack[-1].append(value_223)
                            value_224 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_217, value_223)
                            _stmt_stack[-1].append(value_224)
                            value_225 = _Cell(value_224)
                            _stmt_stack[-1].append(value_225)
                            value_226 = " = "
                            value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
                            _stmt_stack[-1].append(value_227)
                            value_228 = _Cell(value_227)
                            _stmt_stack[-1].append(value_228)
                            value_229 = local_t2p_l1885_76ecdb8310_22
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230)
                            _stmt_stack[-1].append(value_231)
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = _Cell(value_233)
                            _stmt_stack[-1].append(value_234)
                            value_235 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_228, value_234)
                            _stmt_stack[-1].append(value_235)
                            value_236 = _Cell(value_235)
                            _stmt_stack[-1].append(value_236)
                            value_237 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_225, value_236)
                            _stmt_stack[-1].append(value_237)
                            value_238 = _Cell(value_237)
                            _stmt_stack[-1].append(value_238)
                            value_239 = "("
                            value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
                            _stmt_stack[-1].append(value_240)
                            value_241 = _Cell(value_240)
                            _stmt_stack[-1].append(value_241)
                            value_242 = local_t2p_l1883_7eedaf20ca_14
                            value_243 = _Cell(value_242)
                            _stmt_stack[-1].append(value_243)
                            value_244 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_243)
                            _stmt_stack[-1].append(value_244)
                            value_245 = _Cell(value_244)
                            _stmt_stack[-1].append(value_245)
                            value_246 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_245)
                            _stmt_stack[-1].append(value_246)
                            value_247 = _Cell(value_246)
                            _stmt_stack[-1].append(value_247)
                            value_248 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_241, value_247)
                            _stmt_stack[-1].append(value_248)
                            value_249 = _Cell(value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = ", "
                            value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_250,))
                            _stmt_stack[-1].append(value_251)
                            value_252 = _Cell(value_251)
                            _stmt_stack[-1].append(value_252)
                            value_253 = local_t2p_l1884_e2935acd67_18
                            value_254 = _Cell(value_253)
                            _stmt_stack[-1].append(value_254)
                            value_255 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_254)
                            _stmt_stack[-1].append(value_255)
                            value_256 = _Cell(value_255)
                            _stmt_stack[-1].append(value_256)
                            value_257 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_256)
                            _stmt_stack[-1].append(value_257)
                            value_258 = _Cell(value_257)
                            _stmt_stack[-1].append(value_258)
                            value_259 = ");"
                            value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_259,))
                            _stmt_stack[-1].append(value_260)
                            value_261 = _Cell(value_260)
                            _stmt_stack[-1].append(value_261)
                            value_262 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_258, value_261)
                            _stmt_stack[-1].append(value_262)
                            value_263 = _Cell(value_262)
                            _stmt_stack[-1].append(value_263)
                            value_264 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_252, value_263)
                            _stmt_stack[-1].append(value_264)
                            value_265 = _Cell(value_264)
                            _stmt_stack[-1].append(value_265)
                            value_266 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_249, value_265)
                            _stmt_stack[-1].append(value_266)
                            value_267 = _Cell(value_266)
                            _stmt_stack[-1].append(value_267)
                            value_268 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_238, value_267)
                            _stmt_stack[-1].append(value_268)
                            value_269 = _Cell(value_268)
                            _stmt_stack[-1].append(value_269)
                            value_270 = _roots.keep(_Vector([value_269], 1))
                            local_t2p_l1897_b3d2fb176d_270 = _roots.bind(_Cell(value_270))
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
                        value_272 = _roots.keep(local_t2p_l1897_b3d2fb176d_270)
                        value_273 = value_272
                    value_274 = _Cell(value_273)
                    _stmt_stack[-1].append(value_274)
                    value_275 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_210, value_212, value_214, value_274)
                    _stmt_stack[-1].append(value_275)
                    value_276 = value_275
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
                with _roots.heap.scope_context:
                    try:
                        value_277 = local_t2p_l1878_8fe7fe1461_3.get()
                        local_t2p_l1898_567562dcd4_277 = value_277
                        _roots.scopes[-1].append(local_t2p_l1898_567562dcd4_277)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_279 = local_t2p_l1898_567562dcd4_277
                        value_280 = _Cell(value_279)
                        _stmt_stack[-1].append(value_280)
                        value_281 = "write"
                        value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_281,))
                        _stmt_stack[-1].append(value_282)
                        value_283 = _Cell(value_282)
                        _stmt_stack[-1].append(value_283)
                        value_284 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_280, value_283)
                        _stmt_stack[-1].append(value_284)
                        local_t2p_l1899_e0223ac5aa_284 = value_284
                        _roots.scopes[-1].append(local_t2p_l1899_e0223ac5aa_284)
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
                        value_286 = local_t2p_l1898_567562dcd4_277
                        value_287 = _Cell(value_286)
                        _stmt_stack[-1].append(value_287)
                        value_288 = local_t2p_l1899_e0223ac5aa_284
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_287, value_289)
                        _stmt_stack[-1].append(value_290)
                        local_t2p_l1900_6b9eb2f883_290 = value_290
                        _roots.scopes[-1].append(local_t2p_l1900_6b9eb2f883_290)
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
                    value_292 = local_t2p_l1900_6b9eb2f883_290
                    value_293 = _Cell(value_292)
                    _stmt_stack[-1].append(value_293)
                    value_294 = local_t2p_l1898_567562dcd4_277
                    value_295 = _Cell(value_294)
                    _stmt_stack[-1].append(value_295)
                    value_296 = local_t2p_l1899_e0223ac5aa_284
                    value_297 = _Cell(value_296)
                    _stmt_stack[-1].append(value_297)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_298 = "if (!"
                            value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_298,))
                            _stmt_stack[-1].append(value_299)
                            value_300 = _Cell(value_299)
                            _stmt_stack[-1].append(value_300)
                            value_301 = local_t2p_l1886_7ac3c057ab_26
                            value_302 = _Cell(value_301)
                            _stmt_stack[-1].append(value_302)
                            value_303 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_302)
                            _stmt_stack[-1].append(value_303)
                            value_304 = _Cell(value_303)
                            _stmt_stack[-1].append(value_304)
                            value_305 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_304)
                            _stmt_stack[-1].append(value_305)
                            value_306 = _Cell(value_305)
                            _stmt_stack[-1].append(value_306)
                            value_307 = ".valid) return INVALID;"
                            value_308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_307,))
                            _stmt_stack[-1].append(value_308)
                            value_309 = _Cell(value_308)
                            _stmt_stack[-1].append(value_309)
                            value_310 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_306, value_309)
                            _stmt_stack[-1].append(value_310)
                            value_311 = _Cell(value_310)
                            _stmt_stack[-1].append(value_311)
                            value_312 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_300, value_311)
                            _stmt_stack[-1].append(value_312)
                            value_313 = _Cell(value_312)
                            _stmt_stack[-1].append(value_313)
                            value_314 = _roots.keep(_Vector([value_313], 1))
                            local_t2p_l1901_1e9e4abafe_314 = _roots.bind(_Cell(value_314))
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
                        value_316 = _roots.keep(local_t2p_l1901_1e9e4abafe_314)
                        value_317 = value_316
                    value_318 = _Cell(value_317)
                    _stmt_stack[-1].append(value_318)
                    value_319 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_293, value_295, value_297, value_318)
                    _stmt_stack[-1].append(value_319)
                    value_320 = value_319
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
                value_321 = ""
                value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_321,))
                _stmt_stack[-1].append(value_322)
                value_323 = _Cell(value_322)
                _stmt_stack[-1].append(value_323)
                value_324 = local_t2p_l1886_7ac3c057ab_26
                value_325 = _Cell(value_324)
                _stmt_stack[-1].append(value_325)
                value_326 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_325)
                _stmt_stack[-1].append(value_326)
                value_327 = _Cell(value_326)
                _stmt_stack[-1].append(value_327)
                value_328 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_327)
                _stmt_stack[-1].append(value_328)
                value_329 = _Cell(value_328)
                _stmt_stack[-1].append(value_329)
                value_330 = ".data"
                value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_330,))
                _stmt_stack[-1].append(value_331)
                value_332 = _Cell(value_331)
                _stmt_stack[-1].append(value_332)
                value_333 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_329, value_332)
                _stmt_stack[-1].append(value_333)
                value_334 = _Cell(value_333)
                _stmt_stack[-1].append(value_334)
                value_335 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_323, value_334)
                _stmt_stack[-1].append(value_335)
                _roots.operands[0].append(value_335)
                return value_335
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
            try:
                value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_336)
                return value_336
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c08968959d = False
def fn____npm_cache_packages_e149b34141797f1bdf_c08968959d(state, local_t2p_l2126_883c1cfee5_0, local_t2p_l2127_9e69c2e225_1, local_t2p_l2128_b9cd7f34da_2, local_t2p_l2129_037c0c526d_3, local_t2p_l2130_58ab0aff0d_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c08968959d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c08968959d, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c08968959d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c08968959d = True
    with state._heap.frame(state, (local_t2p_l2126_883c1cfee5_0, local_t2p_l2127_9e69c2e225_1, local_t2p_l2128_b9cd7f34da_2, local_t2p_l2129_037c0c526d_3, local_t2p_l2130_58ab0aff0d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l2129_037c0c526d_3.get()
                        local_t2p_l2131_81d0144348_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2131_81d0144348_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2131_81d0144348_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "write"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2132_a3de062bdb_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2132_a3de062bdb_13)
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
                        value_15 = local_t2p_l2131_81d0144348_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2132_a3de062bdb_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2133_a1f614e70a_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2133_a1f614e70a_19)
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
                    value_21 = local_t2p_l2133_a1f614e70a_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l2131_81d0144348_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l2132_a3de062bdb_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_27 = "if (!("
                            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l2130_58ab0aff0d_4.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = " instanceof File)) return INVALID;"
                            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_33, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_29, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _roots.keep(_Vector([value_40], 1))
                            local_t2p_l2134_d72e05915b_41 = _roots.bind(_Cell(value_41))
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
                        value_43 = _roots.keep(local_t2p_l2134_d72e05915b_41)
                        value_44 = value_43
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = value_46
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
            try:
                value_48 = local_t2p_l2130_58ab0aff0d_4.get()
                _roots.operands[0].append(value_48)
                return value_48
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_49)
                return value_49
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4586195d40 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4586195d40(state, local_t2p_l2400_f66aabf3ee_0, local_t2p_l2401_867febf691_1, local_t2p_l2402_533fd0da7e_2, local_t2p_l2403_13502bb314_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4586195d40"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4586195d40, unit_3096248fcb8f, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4586195d40:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4586195d40 = True
    with state._heap.frame(state, (local_t2p_l2400_f66aabf3ee_0, local_t2p_l2401_867febf691_1, local_t2p_l2402_533fd0da7e_2, local_t2p_l2403_13502bb314_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2401_867febf691_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2403_13502bb314_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2400_f66aabf3ee_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2403_13502bb314_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2403_13502bb314_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_75aea2ee24(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b6806a3b05 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b6806a3b05(state, local_t2p_l2504_d6031db121_0, local_t2p_l2505_1c3aa28386_1, local_t2p_l2506_34ed1a4d15_2, local_t2p_l2507_bb95c5d350_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b6806a3b05"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b6806a3b05, unit_c5fed1039dd5, unit_d68edc6a040f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b6806a3b05:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_c as unit_d68edc6a040f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b6806a3b05 = True
    with state._heap.frame(state, (local_t2p_l2504_d6031db121_0, local_t2p_l2505_1c3aa28386_1, local_t2p_l2506_34ed1a4d15_2, local_t2p_l2507_bb95c5d350_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2505_1c3aa28386_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2507_bb95c5d350_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2504_d6031db121_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2507_bb95c5d350_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2507_bb95c5d350_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2507_bb95c5d350_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2507_bb95c5d350_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_bf8ee62717(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_230b6a44f7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_230b6a44f7(state, local_t2p_l2508_dd3d0ef52f_0, local_t2p_l2509_1ef07e09bb_1, local_t2p_l2510_bf52f78d02_2, local_t2p_l2511_967afc32c6_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_230b6a44f7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_230b6a44f7, unit_71e806ae5b9b, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_230b6a44f7:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_4 as unit_71e806ae5b9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_230b6a44f7 = True
    with state._heap.frame(state, (local_t2p_l2508_dd3d0ef52f_0, local_t2p_l2509_1ef07e09bb_1, local_t2p_l2510_bf52f78d02_2, local_t2p_l2511_967afc32c6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2509_1ef07e09bb_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2511_967afc32c6_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2508_dd3d0ef52f_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2511_967afc32c6_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2511_967afc32c6_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2511_967afc32c6_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2511_967afc32c6_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_c42d2ff937(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9875416322 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9875416322(state, local_t2p_l2548_f7114f6555_0, local_t2p_l2549_8e839331d5_1, local_t2p_l2550_631005aba6_2, local_t2p_l2551_8c75d7a2aa_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9875416322"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9875416322, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9875416322:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9875416322 = True
    with state._heap.frame(state, (local_t2p_l2548_f7114f6555_0, local_t2p_l2549_8e839331d5_1, local_t2p_l2550_631005aba6_2, local_t2p_l2551_8c75d7a2aa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2549_8e839331d5_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2551_8c75d7a2aa_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2548_f7114f6555_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2551_8c75d7a2aa_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2551_8c75d7a2aa_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn____npm_cache_packages_e149b34141797f1bdf_81584b6170(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4e526cf501 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4e526cf501(state, local_t2p_l2556_2afbeb431a_0, local_t2p_l2557_445ce459ce_1, local_t2p_l2558_a8d147778b_2, local_t2p_l2559_02f5992d46_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4e526cf501"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e526cf501, unit_932fa0dc201b, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e526cf501:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e526cf501 = True
    with state._heap.frame(state, (local_t2p_l2556_2afbeb431a_0, local_t2p_l2557_445ce459ce_1, local_t2p_l2558_a8d147778b_2, local_t2p_l2559_02f5992d46_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2557_445ce459ce_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2559_02f5992d46_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2556_2afbeb431a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2559_02f5992d46_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_bf82219f52(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c260cfe9f9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c260cfe9f9(state, local_t2p_l2583_dabd083a48_0, local_t2p_l2584_b154e8de5a_1, local_t2p_l2585_fc2b3daa9a_2, local_t2p_l2586_cf1c9b0c7a_3, local_t2p_l2587_8e0a1c6a47_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c260cfe9f9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c260cfe9f9, unit_b33c606c9e38, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c260cfe9f9:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c260cfe9f9 = True
    with state._heap.frame(state, (local_t2p_l2583_dabd083a48_0, local_t2p_l2584_b154e8de5a_1, local_t2p_l2585_fc2b3daa9a_2, local_t2p_l2586_cf1c9b0c7a_3, local_t2p_l2587_8e0a1c6a47_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2583_dabd083a48_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2587_8e0a1c6a47_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2584_b154e8de5a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2585_fc2b3daa9a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2587_8e0a1c6a47_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_3f02ffc76b(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8945fb0d4c = False
def fn____npm_cache_packages_e149b34141797f1bdf_8945fb0d4c(state, local_t2p_l2696_da3bdc5dc8_0, local_t2p_l2697_70b55e7beb_1, local_t2p_l2698_3ee82b5c41_2, local_t2p_l2699_dcd247604c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8945fb0d4c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8945fb0d4c, unit_3096248fcb8f, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8945fb0d4c:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8945fb0d4c = True
    with state._heap.frame(state, (local_t2p_l2696_da3bdc5dc8_0, local_t2p_l2697_70b55e7beb_1, local_t2p_l2698_3ee82b5c41_2, local_t2p_l2699_dcd247604c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2697_70b55e7beb_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2699_dcd247604c_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2696_da3bdc5dc8_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2699_dcd247604c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2699_dcd247604c_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_14cc7aec9a(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c0342d254f = False
def fn____npm_cache_packages_e149b34141797f1bdf_c0342d254f(state, local_t2p_l3031_e3ebc8b0f0_0, local_t2p_l3032_3e7ef5a2b5_1, local_t2p_l3033_914104506e_2, local_t2p_l3034_9f4bb6f805_3, local_t2p_l3035_32874fe6b3_4, local_t2p_l3036_ba51f21126_5, local_t2p_l3037_3ccd2fb82a_6, local_t2p_l3038_c15ea71d55_7, local_t2p_l3039_8ad486381d_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c0342d254f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0342d254f, unit_c5fed1039dd5, unit_e96060603661
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0342d254f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0342d254f = True
    with state._heap.frame(state, (local_t2p_l3031_e3ebc8b0f0_0, local_t2p_l3032_3e7ef5a2b5_1, local_t2p_l3033_914104506e_2, local_t2p_l3034_9f4bb6f805_3, local_t2p_l3035_32874fe6b3_4, local_t2p_l3036_ba51f21126_5, local_t2p_l3037_3ccd2fb82a_6, local_t2p_l3038_c15ea71d55_7, local_t2p_l3039_8ad486381d_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3031_e3ebc8b0f0_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3032_3e7ef5a2b5_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3033_914104506e_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3034_9f4bb6f805_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3035_32874fe6b3_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3039_8ad486381d_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3036_ba51f21126_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l3037_3ccd2fb82a_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3039_8ad486381d_8.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(0.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_89d0e090e4(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2b695a7e42 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2b695a7e42(state, local_t2p_l3048_68c336cbfb_0, local_t2p_l3049_dcdd7e0113_1, local_t2p_l3050_86be4d9a3c_2, local_t2p_l3051_03092fd97d_3, local_t2p_l3052_cdbf3e323d_4, local_t2p_l3053_64d5eaa8b0_5, local_t2p_l3054_2469e94537_6, local_t2p_l3055_d150929899_7, local_t2p_l3056_654241a421_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2b695a7e42"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b695a7e42, unit_232313f05355, unit_67ea2f6cc884, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b695a7e42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b695a7e42 = True
    with state._heap.frame(state, (local_t2p_l3048_68c336cbfb_0, local_t2p_l3049_dcdd7e0113_1, local_t2p_l3050_86be4d9a3c_2, local_t2p_l3051_03092fd97d_3, local_t2p_l3052_cdbf3e323d_4, local_t2p_l3053_64d5eaa8b0_5, local_t2p_l3054_2469e94537_6, local_t2p_l3055_d150929899_7, local_t2p_l3056_654241a421_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("innerOutput")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l3057_1f04b71e77_12 = value_12
                _roots.scopes[-1].append(local_t2p_l3057_1f04b71e77_12)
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
                value_14 = local_t2p_l3057_1f04b71e77_12
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("generateCheck")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(4.0)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                def value_22():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_22()
                    return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
                value_23 = _roots.keep(value_22())
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_16, value_17, value_18, value_19, value_20, value_21, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l3056_654241a421_8.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l3048_68c336cbfb_0.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l3051_03092fd97d_3.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("innerType")
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l3049_dcdd7e0113_1.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l3050_86be4d9a3c_2.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _roots.keep(_Vector([value_30, value_32, value_39, value_41, value_43], 5))
                        local_t2p_l3058_393c50e273_44 = _roots.bind(_Cell(value_44))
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
                    value_46 = _roots.keep(local_t2p_l3058_393c50e273_44)
                    value_47 = value_46
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("generateCheck")
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(True)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_26, value_28, value_48, value_49, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_52)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l3052_cdbf3e323d_4.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l3059_e17b1495a5_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l3059_e17b1495a5_56)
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
                    value_58 = local_t2p_l3059_e17b1495a5_56
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_59)
                    if value_60:
                        value_62 = local_t2p_l3057_1f04b71e77_12
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_65, value_67)
                        value_69 = not (value_68)
                        value_70 = value_69
                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_70,))
                        _stmt_stack[-1].append(value_71)
                        value_61 = value_71
                    else:
                        value_72 = local_t2p_l3059_e17b1495a5_56
                        value_61 = value_72
                    value_73 = _roots.keep(value_61)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_74)
                if value_75:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_76 = local_t2p_l3056_654241a421_8.get()
                                local_t2p_l3060_d7dffe13b2_76 = value_76
                                _roots.scopes[-1].append(local_t2p_l3060_d7dffe13b2_76)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_78 = local_t2p_l3060_d7dffe13b2_76
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = "write"
                                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                                _stmt_stack[-1].append(value_81)
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_79, value_82)
                                _stmt_stack[-1].append(value_83)
                                local_t2p_l3061_cc8022d6d4_83 = value_83
                                _roots.scopes[-1].append(local_t2p_l3061_cc8022d6d4_83)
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
                                value_85 = local_t2p_l3060_d7dffe13b2_76
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = local_t2p_l3061_cc8022d6d4_83
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_86, value_88)
                                _stmt_stack[-1].append(value_89)
                                local_t2p_l3062_fcd4418959_89 = value_89
                                _roots.scopes[-1].append(local_t2p_l3062_fcd4418959_89)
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
                            value_91 = local_t2p_l3062_fcd4418959_89
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = local_t2p_l3060_d7dffe13b2_76
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l3061_cc8022d6d4_83
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_97 = ""
                                    value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = local_t2p_l3052_cdbf3e323d_4.get()
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_99, value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = " = "
                                    value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = local_t2p_l3057_1f04b71e77_12
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = ";"
                                    value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_116, value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_110, value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_107, value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _roots.keep(_Vector([value_125], 1))
                                    local_t2p_l3063_448bf3ad9f_126 = _roots.bind(_Cell(value_126))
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
                                value_128 = _roots.keep(local_t2p_l3063_448bf3ad9f_126)
                                value_129 = value_128
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_92, value_94, value_96, value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = value_131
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
                else:
                    pass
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
            try:
                value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_133)
                return value_133
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d466e96244 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d466e96244(state, local_t2p_l3114_2b5dd8e47c_0, local_t2p_l3115_b7f9135b16_1, local_t2p_l3116_c5b73a65bf_2, local_t2p_l3117_5fc5e3bfd6_3, local_t2p_l3118_3b84a237d3_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d466e96244"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d466e96244, unit_444b26dc5b65
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d466e96244:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d466e96244 = True
    with state._heap.frame(state, (local_t2p_l3114_2b5dd8e47c_0, local_t2p_l3115_b7f9135b16_1, local_t2p_l3116_c5b73a65bf_2, local_t2p_l3117_5fc5e3bfd6_3, local_t2p_l3118_3b84a237d3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3114_2b5dd8e47c_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3118_3b84a237d3_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3115_b7f9135b16_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3116_c5b73a65bf_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_cd20ef97ea(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_57faf3c068 = False
def fn____npm_cache_packages_e149b34141797f1bdf_57faf3c068(state, local_t2p_l3219_aebbd56fb5_0, local_t2p_l3220_2dd9b2a8c0_1, local_t2p_l3221_3c150a60c9_2, local_t2p_l3222_cfa87a9e7e_3, local_t2p_l3223_9d685d90fa_4, local_t2p_l3224_f2e56703c3_5, local_t2p_l3225_46a14e70c9_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_57faf3c068"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_57faf3c068, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_57faf3c068:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_57faf3c068 = True
    with state._heap.frame(state, (local_t2p_l3219_aebbd56fb5_0, local_t2p_l3220_2dd9b2a8c0_1, local_t2p_l3221_3c150a60c9_2, local_t2p_l3222_cfa87a9e7e_3, local_t2p_l3223_9d685d90fa_4, local_t2p_l3224_f2e56703c3_5, local_t2p_l3225_46a14e70c9_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("elemOutput")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l3226_5037ae6c20_10 = value_10
                _roots.scopes[-1].append(local_t2p_l3226_5037ae6c20_10)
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
                value_12 = local_t2p_l3226_5037ae6c20_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:11456")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("compileChild")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(4.0)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("function compileChild(doc, ctx, schema, accessor, needsValue = true) {\n    const contentLen = doc.content.length;\n    const constantCount = ctx.constants.size;\n    const constantCounter = ctx.constantCounter;\n    const varCounter = ctx.varCounter;\n    try {\n        return generateCheck(doc, ctx, schema, accessor, needsValue);\n    }\n    catch (err) {\n        if (!(err instanceof ZodCompileUnsupportedError) || !err.islandable)\n            throw err;\n        doc.content.length = contentLen;\n        if (ctx.constants.size > constantCount) {\n            const trailing = Array.from(ctx.constants.keys()).slice(constantCount);\n            for (const k of trailing)\n                ctx.constants.delete(k);\n        }\n        ctx.constantCounter = constantCounter;\n        ctx.varCounter = varCounter;\n        return emitRuntimeIsland(doc, ctx, schema, accessor);\n    }\n}")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                def value_20():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_20()
                    return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396), (state, ))
                value_21 = _roots.keep(value_20())
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_14, value_15, value_16, value_17, value_18, value_19, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l3225_46a14e70c9_6.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l3219_aebbd56fb5_0.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l3220_2dd9b2a8c0_1.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l3221_3c150a60c9_2.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _roots.keep(_Vector([value_28, value_30, value_34, value_38], 4))
                        local_t2p_l3227_038c017f9f_39 = _roots.bind(_Cell(value_39))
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
                    value_41 = _roots.keep(local_t2p_l3227_038c017f9f_39)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("compileChild")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(True)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_24, value_26, value_43, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_47)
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
                with _roots.heap.scope_context:
                    try:
                        value_49 = local_t2p_l3225_46a14e70c9_6.get()
                        local_t2p_l3228_178f1589fd_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l3228_178f1589fd_49)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l3228_178f1589fd_49
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = "write"
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_52, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l3229_37f4c55120_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l3229_37f4c55120_56)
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
                        value_58 = local_t2p_l3228_178f1589fd_49
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l3229_37f4c55120_56
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_59, value_61)
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l3230_face99d4a9_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l3230_face99d4a9_62)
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
                    value_64 = local_t2p_l3230_face99d4a9_62
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l3228_178f1589fd_49
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l3229_37f4c55120_56
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_70 = "return "
                            value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = local_t2p_l3226_5037ae6c20_10
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = ";"
                            value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_78, value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_72, value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = _roots.keep(_Vector([value_85], 1))
                            local_t2p_l3231_c7aa039632_86 = _roots.bind(_Cell(value_86))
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
                        value_88 = _roots.keep(local_t2p_l3231_c7aa039632_86)
                        value_89 = value_88
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_65, value_67, value_69, value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = value_91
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
            try:
                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_93)
                return value_93
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8749d10d92 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8749d10d92(state, local_t2p_l3288_8952e1f7b5_0, local_t2p_l3289_9e43a8427a_1, local_t2p_l3290_a0e75e4445_2, local_t2p_l3291_be3d168630_3, local_t2p_l3292_0ac763669d_4, local_t2p_l3293_21507ef8c5_5, local_t2p_l3294_5eb8c8f3f4_6, local_t2p_l3295_3bf6f7cfa3_7, local_t2p_l3296_79c1228758_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8749d10d92"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8749d10d92, unit_3096248fcb8f, unit_4d89f1d7a209, unit_932fa0dc201b, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8749d10d92:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8749d10d92 = True
    with state._heap.frame(state, (local_t2p_l3288_8952e1f7b5_0, local_t2p_l3289_9e43a8427a_1, local_t2p_l3290_a0e75e4445_2, local_t2p_l3291_be3d168630_3, local_t2p_l3292_0ac763669d_4, local_t2p_l3293_21507ef8c5_5, local_t2p_l3294_5eb8c8f3f4_6, local_t2p_l3295_3bf6f7cfa3_7, local_t2p_l3296_79c1228758_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l3296_79c1228758_8.get()
                        local_t2p_l3297_4ae10a3053_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l3297_4ae10a3053_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l3297_4ae10a3053_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "write"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l3298_24bdbc7fc2_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l3298_24bdbc7fc2_17)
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
                        value_19 = local_t2p_l3297_4ae10a3053_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l3298_24bdbc7fc2_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l3299_adbb96c145_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l3299_adbb96c145_23)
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
                    value_25 = local_t2p_l3299_adbb96c145_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l3297_4ae10a3053_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l3298_24bdbc7fc2_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = "if ("
                            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l3291_be3d168630_3.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_33, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = " < "
                            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l3289_9e43a8427a_1.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = ".length) {"
                            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_48, value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_44, value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_41, value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _roots.keep(_Vector([value_57], 1))
                            local_t2p_l3300_7db9375bac_58 = _roots.bind(_Cell(value_58))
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
                        value_60 = _roots.keep(local_t2p_l3300_7db9375bac_58)
                        value_61 = value_60
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = value_63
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
                with _roots.heap.scope_context:
                    try:
                        value_65 = local_t2p_l3296_79c1228758_8.get()
                        local_t2p_l3301_3ebd075ef5_65 = value_65
                        _roots.scopes[-1].append(local_t2p_l3301_3ebd075ef5_65)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_67 = local_t2p_l3301_3ebd075ef5_65
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = "indented"
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_68, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l3302_0fb35d07b8_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l3302_0fb35d07b8_72)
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
                        value_74 = local_t2p_l3301_3ebd075ef5_65
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l3302_0fb35d07b8_72
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_75, value_77)
                        _stmt_stack[-1].append(value_78)
                        local_t2p_l3303_ce5fb1c96b_78 = value_78
                        _roots.scopes[-1].append(local_t2p_l3303_ce5fb1c96b_78)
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
                    value_80 = local_t2p_l3303_ce5fb1c96b_78
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = local_t2p_l3301_3ebd075ef5_65
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = local_t2p_l3302_0fb35d07b8_72
                    value_85 = _Cell(value_84)
                    _stmt_stack[-1].append(value_85)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_86 = _Cell("")
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell(1.0)
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell("(d2) => {\n                    const elemVar = newVar(ctx);\n                    d2.write(`const ${elemVar} = ${accessor}[${i}];`);\n                    const elemOutput = compileChild(d2, ctx, itemSchema, elemVar);\n                    d2.write(`${outputVar}[${i}] = ${elemOutput};`);\n                }")
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(False)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(True)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l3288_8952e1f7b5_0.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = local_t2p_l3289_9e43a8427a_1.get()
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l3290_a0e75e4445_2.get()
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = local_t2p_l3291_be3d168630_3.get()
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = local_t2p_l3292_0ac763669d_4.get()
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            def value_101(capture0, capture1, capture2, capture3, capture4):
                                def invoke(argument5, argument6, argument7, argument8):
                                    return unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_1a3b75edf7(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                def clone():
                                    value_102 = capture0.get()
                                    value_103 = _storage._copy_e18b50ad06c684(value_102, True)
                                    value_104 = _Cell(value_103)
                                    value_105 = capture1.get()
                                    value_106 = _storage._copy_e18b50ad06c684(value_105, True)
                                    value_107 = _Cell(value_106)
                                    value_108 = capture2.get()
                                    value_109 = _Cell(value_108)
                                    value_110 = capture3.get()
                                    value_111 = _Cell(value_110)
                                    value_112 = capture4.get()
                                    value_113 = _Cell(value_112)
                                    return value_101(value_104, value_107, value_109, value_111, value_113)
                                return _Function(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_1a3b75edf7, invoke, clone, state._function_code(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_1a3b75edf7), (state, capture0, capture1, capture2, capture3, capture4,))
                            value_114 = _roots.keep(value_101(value_92, value_94, value_96, value_98, value_100))
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_86, value_87, value_88, value_89, value_90, value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = _roots.keep(_Vector([value_117], 1))
                            local_t2p_l3304_8f1b7861fd_118 = _roots.bind(_Cell(value_118))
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
                        value_120 = _roots.keep(local_t2p_l3304_8f1b7861fd_118)
                        value_121 = value_120
                    value_122 = _Cell(value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_81, value_83, value_85, value_122)
                    _stmt_stack[-1].append(value_123)
                    value_124 = value_123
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
                with _roots.heap.scope_context:
                    try:
                        value_125 = local_t2p_l3296_79c1228758_8.get()
                        local_t2p_l3305_ec3a25ea52_125 = value_125
                        _roots.scopes[-1].append(local_t2p_l3305_ec3a25ea52_125)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_127 = local_t2p_l3305_ec3a25ea52_125
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = "write"
                        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_128, value_131)
                        _stmt_stack[-1].append(value_132)
                        local_t2p_l3306_19165e2f02_132 = value_132
                        _roots.scopes[-1].append(local_t2p_l3306_19165e2f02_132)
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
                        value_134 = local_t2p_l3305_ec3a25ea52_125
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = local_t2p_l3306_19165e2f02_132
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_135, value_137)
                        _stmt_stack[-1].append(value_138)
                        local_t2p_l3307_40083859ad_138 = value_138
                        _roots.scopes[-1].append(local_t2p_l3307_40083859ad_138)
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
                    value_140 = local_t2p_l3307_40083859ad_138
                    value_141 = _Cell(value_140)
                    _stmt_stack[-1].append(value_141)
                    value_142 = local_t2p_l3305_ec3a25ea52_125
                    value_143 = _Cell(value_142)
                    _stmt_stack[-1].append(value_143)
                    value_144 = local_t2p_l3306_19165e2f02_132
                    value_145 = _Cell(value_144)
                    _stmt_stack[-1].append(value_145)
                    with _roots.heap.scope_context:
                        try:
                            value_146 = "} else {"
                            value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
                            value_148 = _Cell(value_147)
                            value_149 = _Vector([value_148], 1)
                            local_t2p_l3308_b3a8b36d9a_149 = _roots.bind(_Cell(value_149))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_151 = _roots.keep(local_t2p_l3308_b3a8b36d9a_149)
                        value_152 = value_151
                    value_153 = _Cell(value_152)
                    _stmt_stack[-1].append(value_153)
                    value_154 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_141, value_143, value_145, value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = value_154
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
                with _roots.heap.scope_context:
                    try:
                        value_156 = local_t2p_l3296_79c1228758_8.get()
                        local_t2p_l3309_9f67228dee_156 = value_156
                        _roots.scopes[-1].append(local_t2p_l3309_9f67228dee_156)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_158 = local_t2p_l3309_9f67228dee_156
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = "indented"
                        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_159, value_162)
                        _stmt_stack[-1].append(value_163)
                        local_t2p_l3310_6abd56cffb_163 = value_163
                        _roots.scopes[-1].append(local_t2p_l3310_6abd56cffb_163)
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
                        value_165 = local_t2p_l3309_9f67228dee_156
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = local_t2p_l3310_6abd56cffb_163
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_166, value_168)
                        _stmt_stack[-1].append(value_169)
                        local_t2p_l3311_1e7ef4ad66_169 = value_169
                        _roots.scopes[-1].append(local_t2p_l3311_1e7ef4ad66_169)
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
                    value_171 = local_t2p_l3311_1e7ef4ad66_169
                    value_172 = _Cell(value_171)
                    _stmt_stack[-1].append(value_172)
                    value_173 = local_t2p_l3309_9f67228dee_156
                    value_174 = _Cell(value_173)
                    _stmt_stack[-1].append(value_174)
                    value_175 = local_t2p_l3310_6abd56cffb_163
                    value_176 = _Cell(value_175)
                    _stmt_stack[-1].append(value_176)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_177 = _Cell("")
                            _stmt_stack[-1].append(value_177)
                            value_178 = _Cell(1.0)
                            _stmt_stack[-1].append(value_178)
                            value_179 = _Cell("(d2) => {\n                    // Middle rung: absence supplies nothing in its place, so truncate rather than running the item on `undefined` and keeping what it invents. Mirrors the leading gate in `handleTupleResults`.\n                    if (dropsWhenAbsent(itemSchema)) {\n                        d2.write(`${outputVar}.length = ${i};`);\n                        return;\n                    }\n                    const elemVar = newVar(ctx);\n                    const branchVar = newVar(ctx);\n                    d2.write(`const ${elemVar} = undefined;`);\n                    d2.write(`const ${branchVar} = (() => {`);\n                    d2.indented((d3) => {\n                        const elemOutput = compileChild(d3, ctx, itemSchema, elemVar);\n                        d3.write(`return ${elemOutput};`);\n                    });\n                    d2.write(`})();`);\n                    d2.write(`if (${branchVar} === INVALID || ${branchVar} === undefined) ${outputVar}.length = ${i};`);\n                    d2.write(`else ${outputVar}[${i}] = ${branchVar};`);\n                }")
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell(False)
                            _stmt_stack[-1].append(value_180)
                            value_181 = _Cell(True)
                            _stmt_stack[-1].append(value_181)
                            value_182 = local_t2p_l3288_8952e1f7b5_0.get()
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell(value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = local_t2p_l3290_a0e75e4445_2.get()
                            _stmt_stack[-1].append(value_184)
                            value_185 = _Cell(value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = local_t2p_l3291_be3d168630_3.get()
                            _stmt_stack[-1].append(value_186)
                            value_187 = _Cell(value_186)
                            _stmt_stack[-1].append(value_187)
                            value_188 = local_t2p_l3292_0ac763669d_4.get()
                            _stmt_stack[-1].append(value_188)
                            value_189 = _Cell(value_188)
                            _stmt_stack[-1].append(value_189)
                            def value_190(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6, argument7):
                                    return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_656c81a8bf(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                def clone():
                                    value_191 = capture0.get()
                                    value_192 = _storage._copy_e18b50ad06c684(value_191, True)
                                    value_193 = _Cell(value_192)
                                    value_194 = capture1.get()
                                    value_195 = _Cell(value_194)
                                    value_196 = capture2.get()
                                    value_197 = _Cell(value_196)
                                    value_198 = capture3.get()
                                    value_199 = _Cell(value_198)
                                    return value_190(value_193, value_195, value_197, value_199)
                                return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_656c81a8bf, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_656c81a8bf), (state, capture0, capture1, capture2, capture3,))
                            value_200 = _roots.keep(value_190(value_183, value_185, value_187, value_189))
                            value_201 = _Cell(value_200)
                            _stmt_stack[-1].append(value_201)
                            value_202 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_177, value_178, value_179, value_180, value_181, value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = _Cell(value_202)
                            _stmt_stack[-1].append(value_203)
                            value_204 = _roots.keep(_Vector([value_203], 1))
                            local_t2p_l3312_45632b74b8_204 = _roots.bind(_Cell(value_204))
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
                        value_206 = _roots.keep(local_t2p_l3312_45632b74b8_204)
                        value_207 = value_206
                    value_208 = _Cell(value_207)
                    _stmt_stack[-1].append(value_208)
                    value_209 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_172, value_174, value_176, value_208)
                    _stmt_stack[-1].append(value_209)
                    value_210 = value_209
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
                with _roots.heap.scope_context:
                    try:
                        value_211 = local_t2p_l3296_79c1228758_8.get()
                        local_t2p_l3313_2444d29389_211 = value_211
                        _roots.scopes[-1].append(local_t2p_l3313_2444d29389_211)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_213 = local_t2p_l3313_2444d29389_211
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = "write"
                        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_214, value_217)
                        _stmt_stack[-1].append(value_218)
                        local_t2p_l3314_2cf82e7b8c_218 = value_218
                        _roots.scopes[-1].append(local_t2p_l3314_2cf82e7b8c_218)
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
                        value_220 = local_t2p_l3313_2444d29389_211
                        value_221 = _Cell(value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = local_t2p_l3314_2cf82e7b8c_218
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_221, value_223)
                        _stmt_stack[-1].append(value_224)
                        local_t2p_l3315_861362f56d_224 = value_224
                        _roots.scopes[-1].append(local_t2p_l3315_861362f56d_224)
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
                    value_226 = local_t2p_l3315_861362f56d_224
                    value_227 = _Cell(value_226)
                    _stmt_stack[-1].append(value_227)
                    value_228 = local_t2p_l3313_2444d29389_211
                    value_229 = _Cell(value_228)
                    _stmt_stack[-1].append(value_229)
                    value_230 = local_t2p_l3314_2cf82e7b8c_218
                    value_231 = _Cell(value_230)
                    _stmt_stack[-1].append(value_231)
                    with _roots.heap.scope_context:
                        try:
                            value_232 = "}"
                            value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_232,))
                            value_234 = _Cell(value_233)
                            value_235 = _Vector([value_234], 1)
                            local_t2p_l3316_a145409be9_235 = _roots.bind(_Cell(value_235))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_237 = _roots.keep(local_t2p_l3316_a145409be9_235)
                        value_238 = value_237
                    value_239 = _Cell(value_238)
                    _stmt_stack[-1].append(value_239)
                    value_240 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_227, value_229, value_231, value_239)
                    _stmt_stack[-1].append(value_240)
                    value_241 = value_240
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
            try:
                value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_242)
                return value_242
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c717ca70bf = False
def fn____npm_cache_packages_e149b34141797f1bdf_c717ca70bf(state, local_t2p_l3429_63710d4066_0, local_t2p_l3430_8832e9f036_1, local_t2p_l3431_7efa26e397_2, local_t2p_l3432_b567047241_3, local_t2p_l3433_3dfeed0be0_4, local_t2p_l3434_2dadb68442_5, local_t2p_l3435_16ace346fe_6, local_t2p_l3436_7659c0dd3a_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c717ca70bf"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c717ca70bf, unit_444b26dc5b65, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c717ca70bf:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c717ca70bf = True
    with state._heap.frame(state, (local_t2p_l3429_63710d4066_0, local_t2p_l3430_8832e9f036_1, local_t2p_l3431_7efa26e397_2, local_t2p_l3432_b567047241_3, local_t2p_l3433_3dfeed0be0_4, local_t2p_l3434_2dadb68442_5, local_t2p_l3435_16ace346fe_6, local_t2p_l3436_7659c0dd3a_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l3429_63710d4066_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3430_8832e9f036_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3431_7efa26e397_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3432_b567047241_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3436_7659c0dd3a_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3433_3dfeed0be0_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3434_2dadb68442_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3436_7659c0dd3a_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_551cb1a2f4(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_64f3eeea37 = False
def fn____npm_cache_packages_e149b34141797f1bdf_64f3eeea37(state, local_t2p_l3437_6e9effaa11_0, local_t2p_l3438_7e72767801_1, local_t2p_l3439_52c1a563ac_2, local_t2p_l3440_f3d3d34c4e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_64f3eeea37"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_64f3eeea37, unit_00ad6fb9aff2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_64f3eeea37:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_64f3eeea37 = True
    with state._heap.frame(state, (local_t2p_l3437_6e9effaa11_0, local_t2p_l3438_7e72767801_1, local_t2p_l3439_52c1a563ac_2, local_t2p_l3440_f3d3d34c4e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3438_7e72767801_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3440_f3d3d34c4e_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3437_6e9effaa11_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3440_f3d3d34c4e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3440_f3d3d34c4e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_009043dc63(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b466e928f3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b466e928f3(state, local_t2p_l3563_01dfb641a8_0, local_t2p_l3564_6062cf8774_1, local_t2p_l3565_edc7bc94bb_2, local_t2p_l3566_2e9f5dc92c_3, local_t2p_l3567_d118b66780_4, local_t2p_l3568_9929d6fc6f_5, local_t2p_l3569_ec4e60a7e1_6, local_t2p_l3570_2af2e6821a_7, local_t2p_l3571_8576c99ce4_8, local_t2p_l3572_054189089b_9):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b466e928f3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b466e928f3, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b466e928f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b466e928f3 = True
    with state._heap.frame(state, (local_t2p_l3563_01dfb641a8_0, local_t2p_l3564_6062cf8774_1, local_t2p_l3565_edc7bc94bb_2, local_t2p_l3566_2e9f5dc92c_3, local_t2p_l3567_d118b66780_4, local_t2p_l3568_9929d6fc6f_5, local_t2p_l3569_ec4e60a7e1_6, local_t2p_l3570_2af2e6821a_7, local_t2p_l3571_8576c99ce4_8, local_t2p_l3572_054189089b_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_11 = local_t2p_l3572_054189089b_9.get()
                        local_t2p_l3573_88326ceb44_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l3573_88326ceb44_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l3573_88326ceb44_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "write"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l3574_14e620f517_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l3574_14e620f517_18)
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
                        value_20 = local_t2p_l3573_88326ceb44_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l3574_14e620f517_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l3575_3c3b1571fb_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l3575_3c3b1571fb_24)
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
                    value_26 = local_t2p_l3575_3c3b1571fb_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l3573_88326ceb44_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l3574_14e620f517_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = "const "
                            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l3564_6062cf8774_1.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = " = "
                            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_38, value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_34, value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l3567_d118b66780_4.get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = "["
                            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_51, value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l3568_9929d6fc6f_5.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = "];"
                            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_62, value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_56, value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_45, value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = _roots.keep(_Vector([value_71], 1))
                            local_t2p_l3576_49738b6733_72 = _roots.bind(_Cell(value_72))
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
                        value_74 = _roots.keep(local_t2p_l3576_49738b6733_72)
                        value_75 = value_74
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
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
                with _roots.heap.scope_context:
                    try:
                        value_79 = local_t2p_l3572_054189089b_9.get()
                        local_t2p_l3577_d234fabb1c_79 = value_79
                        _roots.scopes[-1].append(local_t2p_l3577_d234fabb1c_79)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l3577_d234fabb1c_79
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = "write"
                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_82, value_85)
                        _stmt_stack[-1].append(value_86)
                        local_t2p_l3578_65c3bac1b9_86 = value_86
                        _roots.scopes[-1].append(local_t2p_l3578_65c3bac1b9_86)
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
                        value_88 = local_t2p_l3577_d234fabb1c_79
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = local_t2p_l3578_65c3bac1b9_86
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_89, value_91)
                        _stmt_stack[-1].append(value_92)
                        local_t2p_l3579_bbf169cd2e_92 = value_92
                        _roots.scopes[-1].append(local_t2p_l3579_bbf169cd2e_92)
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
                    value_94 = local_t2p_l3579_bbf169cd2e_92
                    value_95 = _Cell(value_94)
                    _stmt_stack[-1].append(value_95)
                    value_96 = local_t2p_l3577_d234fabb1c_79
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = local_t2p_l3578_65c3bac1b9_86
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_100 = "if ("
                            value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l3564_6062cf8774_1.get()
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_102, value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = " === \"__proto__\" || !"
                            value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = local_t2p_l3566_2e9f5dc92c_3.get()
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_111, value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_108, value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = ".call("
                            value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
                            _stmt_stack[-1].append(value_123)
                            value_124 = _Cell(value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = local_t2p_l3563_01dfb641a8_0.get()
                            _stmt_stack[-1].append(value_125)
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_124, value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = ", "
                            value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = local_t2p_l3564_6062cf8774_1.get()
                            _stmt_stack[-1].append(value_134)
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = ")) continue;"
                            value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell(value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_137, value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = _Cell(value_141)
                            _stmt_stack[-1].append(value_142)
                            value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_133, value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_130, value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_121, value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = _roots.keep(_Vector([value_148], 1))
                            local_t2p_l3580_bc63e2169a_149 = _roots.bind(_Cell(value_149))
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
                        value_151 = _roots.keep(local_t2p_l3580_bc63e2169a_149)
                        value_152 = value_151
                    value_153 = _Cell(value_152)
                    _stmt_stack[-1].append(value_153)
                    value_154 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_95, value_97, value_99, value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = value_154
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
                value_156 = local_t2p_l3565_edc7bc94bb_2.get()
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                with _roots.heap.scope_context:
                    try:
                        value_160 = local_t2p_l3572_054189089b_9.get()
                        value_161 = _Cell(value_160)
                        value_162 = _Vector([value_161], 1)
                        local_t2p_l3581_711811e5e0_162 = _roots.bind(_Cell(value_162))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_164 = _roots.keep(local_t2p_l3581_711811e5e0_162)
                    value_165 = value_164
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell("body")
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(True)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_157, value_159, value_166, value_167, value_168)
                _stmt_stack[-1].append(value_169)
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
            try:
                value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_170)
                return value_170
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8254700d5e = False
def fn____npm_cache_packages_e149b34141797f1bdf_8254700d5e(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8254700d5e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8254700d5e, unit_00ad6fb9aff2, unit_20d5a04e0279, unit_2fd2b32da27f, unit_5f1acd6a945c, unit_d8c8de904049, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8254700d5e:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_e as unit_20d5a04e0279
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8254700d5e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e940a98acd.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_3b8f4134ae(state)
                    def clone():
                        return value_3()
                    return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_3b8f4134ae, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_3b8f4134ae), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_d27b78f6b9(state)
                    def clone():
                        return value_6()
                    return _Function(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_d27b78f6b9, invoke, clone, state._function_code(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_d27b78f6b9), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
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
                value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_e940a98acd.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_e5475f0453(state)
                    def clone():
                        return value_12()
                    return _Function(unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_e5475f0453, invoke, clone, state._function_code(unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_e5475f0453), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_7077dc6828(state)
                    def clone():
                        return value_15()
                    return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_7077dc6828, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_7077dc6828), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_22cd1b975e = False
def fn____npm_cache_packages_e149b34141797f1bdf_22cd1b975e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_22cd1b975e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_22cd1b975e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_22cd1b975e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_22cd1b975e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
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
