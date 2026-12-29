# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_locate_6684_3d18670564 = False
def fn_vendor_cordis_src_reflect_ts_locate_6684_3d18670564(state, local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3, local_t2p_l57_b6d032597d_4):
    "Generated function: fn_vendor_cordis_src_reflect_ts_locate_6684_3d18670564"
    global _linked_fn_vendor_cordis_src_reflect_ts_locate_6684_3d18670564, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_locate_6684_3d18670564:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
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
        _linked_fn_vendor_cordis_src_reflect_ts_locate_6684_3d18670564 = True
    with state._heap.frame(state, (local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3, local_t2p_l57_b6d032597d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("key")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l58_6c79e4146d_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = _Cell("table")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l59_1390630493_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = _Cell("fiber")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l60_9f8a8b22eb_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l58_6c79e4146d_8.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l56_3eec12e389_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("symbols")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("symbols")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_23, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("isolate")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_21, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l57_b6d032597d_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_32, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_36)
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = local_t2p_l59_1390630493_12.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l56_3eec12e389_3.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("symbols")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("symbols")
                _stmt_stack[-1].append(value_45)
                value_46 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_43, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("isolate")
                _stmt_stack[-1].append(value_48)
                value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_41, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_39, value_52)
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = local_t2p_l60_9f8a8b22eb_16.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l56_3eec12e389_3.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("fiber")
                _stmt_stack[-1].append(value_58)
                value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_60)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_62 = True
                        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_64)
                        value_66 = value_65
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_66:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_67 = _Cell("impl")
                                _stmt_stack[-1].append(value_67)
                                value_68 = _Cell(True)
                                _stmt_stack[-1].append(value_68)
                                value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_67, value_68)
                                _stmt_stack[-1].append(value_69)
                                local_t2p_l61_2f58a2b6a6_69 = _roots.bind(_Cell(value_69))
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_71 = local_t2p_l61_2f58a2b6a6_69.get()
                                _stmt_stack[-1].append(value_71)
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_72, value_74)
                            except (_Return, _Thrown) as _stmt_error:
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
                                        value_76 = local_t2p_l60_9f8a8b22eb_16.get()
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = _Cell(value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = _Cell(value_78)
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = _Cell("provisions")
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_79, value_80)
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = _Cell(value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfStart_282171____ad3381fc82(state, value_82)
                                        _stmt_stack[-1].append(value_83)
                                        local_t2p_l62_b3013a9588_83 = _roots.bind(_Cell(value_83))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_85 = local_t2p_l62_b3013a9588_83.get()
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = _Cell(value_85)
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_86, value_87)
                                        local_t2p_l63_db453540ac_88 = value_88
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_90 = None
                                        try:
                                            try:
                                                def value_92():
                                                    nonlocal local_t2p_l63_db453540ac_88
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_93 = local_t2p_l63_db453540ac_88
                                                                value_94 = value_93 >= 0.0
                                                                value_95 = value_94
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_95:
                                                                break
                                                            try:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_96 = local_t2p_l62_b3013a9588_83.get()
                                                                        _stmt_stack[-1].append(value_96)
                                                                        value_97 = _Cell(value_96)
                                                                        _stmt_stack[-1].append(value_97)
                                                                        value_98 = local_t2p_l63_db453540ac_88
                                                                        value_99 = _Cell(value_98)
                                                                        _stmt_stack[-1].append(value_99)
                                                                        value_100 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_287012____0c06e1dc07(state, value_97, value_99)
                                                                        _stmt_stack[-1].append(value_100)
                                                                        local_t2p_l64_adcd6ff785_100 = value_100
                                                                        _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_100)
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_102 = local_t2p_l64_adcd6ff785_100
                                                                                value_103 = _Cell(value_102)
                                                                                _stmt_stack[-1].append(value_103)
                                                                                value_104 = _Cell("name")
                                                                                _stmt_stack[-1].append(value_104)
                                                                                value_105 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_103, value_104)
                                                                                _stmt_stack[-1].append(value_105)
                                                                                value_106 = _Cell(value_105)
                                                                                _stmt_stack[-1].append(value_106)
                                                                                value_107 = local_t2p_l57_b6d032597d_4.get()
                                                                                _stmt_stack[-1].append(value_107)
                                                                                value_108 = _Cell(value_107)
                                                                                _stmt_stack[-1].append(value_108)
                                                                                value_109 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_106, value_108)
                                                                                value_110 = value_109
                                                                                value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_110,))
                                                                                _stmt_stack[-1].append(value_111)
                                                                                local_t2p_l65_f9c133897b_111 = value_111
                                                                                _roots.scopes[-1].append(local_t2p_l65_f9c133897b_111)
                                                                            value_113 = local_t2p_l65_f9c133897b_111
                                                                            value_114 = _Cell(value_113)
                                                                            _stmt_stack[-1].append(value_114)
                                                                            value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_114)
                                                                            if value_115:
                                                                                value_117 = local_t2p_l64_adcd6ff785_100
                                                                                value_118 = _Cell(value_117)
                                                                                _stmt_stack[-1].append(value_118)
                                                                                value_119 = _Cell("ctx")
                                                                                _stmt_stack[-1].append(value_119)
                                                                                value_120 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_118, value_119)
                                                                                _stmt_stack[-1].append(value_120)
                                                                                value_121 = _Cell(value_120)
                                                                                _stmt_stack[-1].append(value_121)
                                                                                value_122 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                                                _stmt_stack[-1].append(value_122)
                                                                                value_123 = _Cell(value_122)
                                                                                _stmt_stack[-1].append(value_123)
                                                                                value_124 = _Cell("symbols")
                                                                                _stmt_stack[-1].append(value_124)
                                                                                value_125 = _Cell("symbols")
                                                                                _stmt_stack[-1].append(value_125)
                                                                                value_126 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_123, value_124, value_125)
                                                                                _stmt_stack[-1].append(value_126)
                                                                                value_127 = _Cell(value_126)
                                                                                _stmt_stack[-1].append(value_127)
                                                                                value_128 = _Cell("isolate")
                                                                                _stmt_stack[-1].append(value_128)
                                                                                value_129 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_127, value_128)
                                                                                _stmt_stack[-1].append(value_129)
                                                                                value_130 = _Cell(value_129)
                                                                                _stmt_stack[-1].append(value_130)
                                                                                value_131 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_121, value_130)
                                                                                _stmt_stack[-1].append(value_131)
                                                                                value_132 = _Cell(value_131)
                                                                                _stmt_stack[-1].append(value_132)
                                                                                value_133 = local_t2p_l57_b6d032597d_4.get()
                                                                                _stmt_stack[-1].append(value_133)
                                                                                value_134 = _Cell(value_133)
                                                                                _stmt_stack[-1].append(value_134)
                                                                                value_135 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_132, value_134)
                                                                                _stmt_stack[-1].append(value_135)
                                                                                value_136 = _Cell(value_135)
                                                                                _stmt_stack[-1].append(value_136)
                                                                                value_137 = local_t2p_l58_6c79e4146d_8.get()
                                                                                _stmt_stack[-1].append(value_137)
                                                                                value_138 = _Cell(value_137)
                                                                                _stmt_stack[-1].append(value_138)
                                                                                value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                                                                                _stmt_stack[-1].append(value_139)
                                                                                value_140 = _Cell(value_139)
                                                                                _stmt_stack[-1].append(value_140)
                                                                                value_141 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_136, value_140)
                                                                                value_142 = value_141
                                                                                value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_142,))
                                                                                _stmt_stack[-1].append(value_143)
                                                                                value_116 = value_143
                                                                            else:
                                                                                value_144 = local_t2p_l65_f9c133897b_111
                                                                                value_116 = value_144
                                                                            value_145 = _roots.keep(value_116)
                                                                        value_146 = _Cell(value_145)
                                                                        _stmt_stack[-1].append(value_146)
                                                                        value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_146)
                                                                        if value_147:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        try:
                                                                                            value_148 = local_t2p_l64_adcd6ff785_100
                                                                                            local_t2p_l66_5e235f308e_148 = value_148
                                                                                            _roots.scopes[-1].append(local_t2p_l66_5e235f308e_148)
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        with _roots.heap.statement_context:
                                                                                            value_150 = local_t2p_l61_2f58a2b6a6_69.get()
                                                                                            _stmt_stack[-1].append(value_150)
                                                                                            value_151 = _Cell(value_150)
                                                                                            _stmt_stack[-1].append(value_151)
                                                                                            value_152 = local_t2p_l66_5e235f308e_148
                                                                                            value_153 = _Cell(value_152)
                                                                                            _stmt_stack[-1].append(value_153)
                                                                                            value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_151, value_153)
                                                                                        value_155 = local_t2p_l66_5e235f308e_148
                                                                                        value_156 = value_155
                                                                                    value_157 = _roots.keep(value_156)
                                                                        else:
                                                                            pass
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_158 = local_t2p_l62_b3013a9588_83.get()
                                                                    _stmt_stack[-1].append(value_158)
                                                                    value_159 = _Cell(value_158)
                                                                    _stmt_stack[-1].append(value_159)
                                                                    value_160 = local_t2p_l63_db453540ac_88
                                                                    value_161 = value_160 + 1.0
                                                                    value_162 = _Cell(value_161)
                                                                    _stmt_stack[-1].append(value_162)
                                                                    value_163 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_159, value_162)
                                                                    local_t2p_l63_db453540ac_88 = value_163
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                                value_92()
                                            except _Thrown as value_91:
                                                if value_91.type_key == "_exception_e18b50ad06c684":
                                                    with _roots.heap.scope_context:
                                                        local_t2p_l67_c324e1f797_163 = _roots.bind(_Cell(value_91.value))
                                                        with _roots.heap.statement_context:
                                                            value_165 = None
                                                            try:
                                                                try:
                                                                    def value_167():
                                                                        nonlocal local_t2p_l63_db453540ac_88
                                                                        with _roots.heap.statement_context:
                                                                            value_168 = local_t2p_l62_b3013a9588_83.get()
                                                                            _stmt_stack[-1].append(value_168)
                                                                            value_169 = _Cell(value_168)
                                                                            _stmt_stack[-1].append(value_169)
                                                                            value_170 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_169)
                                                                    value_167()
                                                                except _Thrown as value_166:
                                                                    if value_166.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l68_7c1e8a52bd_170 = _roots.bind(_Cell(value_166.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_166:
                                                                value_165 = value_166
                                                            if not isinstance(value_165, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_165):
                                                                        pass
                                                                except BaseException as value_166:
                                                                    value_165 = value_166
                                                            if value_165 is not None:
                                                                raise value_165
                                                        with _roots.heap.statement_context:
                                                            value_172 = local_t2p_l67_c324e1f797_163.get()
                                                            _stmt_stack[-1].append(value_172)
                                                            raise _Thrown("_exception_e18b50ad06c684", value_172, True)
                                                else:
                                                    raise
                                        except BaseException as value_91:
                                            value_90 = value_91
                                        if not isinstance(value_90, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_90):
                                                    def value_173():
                                                        nonlocal local_t2p_l63_db453540ac_88
                                                        with _roots.heap.statement_context:
                                                            value_174 = local_t2p_l62_b3013a9588_83.get()
                                                            _stmt_stack[-1].append(value_174)
                                                            value_175 = _Cell(value_174)
                                                            _stmt_stack[-1].append(value_175)
                                                            value_176 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_175)
                                                    value_173()
                                            except BaseException as value_91:
                                                value_90 = value_91
                                        if value_90 is not None:
                                            raise value_90
                            _stmt_stack.append([])
                            try:
                                value_177 = local_t2p_l61_2f58a2b6a6_69.get()
                                _stmt_stack[-1].append(value_177)
                                value_178 = _Cell(value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_180)
                                if value_181:
                                    _stmt_stack.append([])
                                    try:
                                        def value_182():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_183 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_183)
                                                    local_t2p_l69_b7c6e616fa_183 = value_183
                                                    _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_183)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_185 = local_t2p_l69_b7c6e616fa_183
                                                    value_186 = _Cell(value_185)
                                                    _stmt_stack[-1].append(value_186)
                                                    value_187 = _Cell("impl")
                                                    _stmt_stack[-1].append(value_187)
                                                    value_188 = local_t2p_l61_2f58a2b6a6_69.get()
                                                    _stmt_stack[-1].append(value_188)
                                                    value_189 = _Cell(value_188)
                                                    _stmt_stack[-1].append(value_189)
                                                    value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_189)
                                                    _stmt_stack[-1].append(value_190)
                                                    value_191 = _Cell(value_190)
                                                    _stmt_stack[-1].append(value_191)
                                                    value_192 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_186, value_187, value_191)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_193 = local_t2p_l69_b7c6e616fa_183
                                                value_194 = value_193
                                            return value_194
                                        value_195 = _roots.keep(value_182())
                                        raise _Return(value_195)
                                    except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.statement_context:
                                while True:
                                    _stmt_stack.append([])
                                    try:
                                        value_196 = local_t2p_l59_1390630493_12.get()
                                        _stmt_stack[-1].append(value_196)
                                        value_197 = _Cell(value_196)
                                        _stmt_stack[-1].append(value_197)
                                        value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197)
                                        _stmt_stack[-1].append(value_198)
                                        value_199 = _Cell(value_198)
                                        _stmt_stack[-1].append(value_199)
                                        value_200 = local_t2p_l60_9f8a8b22eb_16.get()
                                        _stmt_stack[-1].append(value_200)
                                        value_201 = _Cell(value_200)
                                        _stmt_stack[-1].append(value_201)
                                        value_202 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_201)
                                        _stmt_stack[-1].append(value_202)
                                        value_203 = _Cell(value_202)
                                        _stmt_stack[-1].append(value_203)
                                        value_204 = _Cell("ctx")
                                        _stmt_stack[-1].append(value_204)
                                        value_205 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_203, value_204)
                                        _stmt_stack[-1].append(value_205)
                                        value_206 = _Cell(value_205)
                                        _stmt_stack[-1].append(value_206)
                                        value_207 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                        _stmt_stack[-1].append(value_207)
                                        value_208 = _Cell(value_207)
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = _Cell("symbols")
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = _Cell("symbols")
                                        _stmt_stack[-1].append(value_210)
                                        value_211 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_208, value_209, value_210)
                                        _stmt_stack[-1].append(value_211)
                                        value_212 = _Cell(value_211)
                                        _stmt_stack[-1].append(value_212)
                                        value_213 = _Cell("isolate")
                                        _stmt_stack[-1].append(value_213)
                                        value_214 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_212, value_213)
                                        _stmt_stack[-1].append(value_214)
                                        value_215 = _Cell(value_214)
                                        _stmt_stack[-1].append(value_215)
                                        value_216 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_206, value_215)
                                        _stmt_stack[-1].append(value_216)
                                        value_217 = _Cell(value_216)
                                        _stmt_stack[-1].append(value_217)
                                        value_218 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_199, value_217)
                                        value_219 = not (value_218)
                                        value_220 = value_219
                                        value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_220,))
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = _Cell(value_221)
                                        _stmt_stack[-1].append(value_222)
                                        value_223 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_222)
                                        value_224 = value_223
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_224:
                                        break
                                    try:
                                        def value_225():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_226 = local_t2p_l59_1390630493_12.get()
                                                        _stmt_stack[-1].append(value_226)
                                                        value_227 = _Cell(value_226)
                                                        _stmt_stack[-1].append(value_227)
                                                        value_228 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_227)
                                                        _stmt_stack[-1].append(value_228)
                                                        value_229 = _Cell(value_228)
                                                        _stmt_stack[-1].append(value_229)
                                                        value_230 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_229)
                                                        value_231 = not (value_230)
                                                        value_232 = value_231
                                                        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_232,))
                                                        _stmt_stack[-1].append(value_233)
                                                        local_t2p_l70_df915044d4_233 = value_233
                                                        _roots.scopes[-1].append(local_t2p_l70_df915044d4_233)
                                                    value_235 = local_t2p_l70_df915044d4_233
                                                    value_236 = _Cell(value_235)
                                                    _stmt_stack[-1].append(value_236)
                                                    value_237 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_236)
                                                    if value_237:
                                                        value_239 = local_t2p_l70_df915044d4_233
                                                        value_238 = value_239
                                                    else:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_240 = _Cell("Object")
                                                                _stmt_stack[-1].append(value_240)
                                                                value_241 = _Cell(True)
                                                                _stmt_stack[-1].append(value_241)
                                                                value_242 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_240, value_241)
                                                                _stmt_stack[-1].append(value_242)
                                                                local_t2p_l71_410ee583b3_242 = value_242
                                                                _roots.scopes[-1].append(local_t2p_l71_410ee583b3_242)
                                                            with _roots.heap.statement_context:
                                                                value_244 = local_t2p_l71_410ee583b3_242
                                                                value_245 = _Cell(value_244)
                                                                _stmt_stack[-1].append(value_245)
                                                                value_246 = "hasOwn"
                                                                value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_246,))
                                                                _stmt_stack[-1].append(value_247)
                                                                value_248 = _Cell(value_247)
                                                                _stmt_stack[-1].append(value_248)
                                                                value_249 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_245, value_248)
                                                                _stmt_stack[-1].append(value_249)
                                                                local_t2p_l72_8a8b358134_249 = value_249
                                                                _roots.scopes[-1].append(local_t2p_l72_8a8b358134_249)
                                                            with _roots.heap.statement_context:
                                                                value_251 = local_t2p_l71_410ee583b3_242
                                                                value_252 = _Cell(value_251)
                                                                _stmt_stack[-1].append(value_252)
                                                                value_253 = local_t2p_l72_8a8b358134_249
                                                                value_254 = _Cell(value_253)
                                                                _stmt_stack[-1].append(value_254)
                                                                value_255 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_252, value_254)
                                                                _stmt_stack[-1].append(value_255)
                                                                local_t2p_l73_0c46b7f83c_255 = value_255
                                                                _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_255)
                                                            value_257 = local_t2p_l73_0c46b7f83c_255
                                                            value_258 = _Cell(value_257)
                                                            _stmt_stack[-1].append(value_258)
                                                            value_259 = local_t2p_l71_410ee583b3_242
                                                            value_260 = _Cell(value_259)
                                                            _stmt_stack[-1].append(value_260)
                                                            value_261 = local_t2p_l72_8a8b358134_249
                                                            value_262 = _Cell(value_261)
                                                            _stmt_stack[-1].append(value_262)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_263 = local_t2p_l59_1390630493_12.get()
                                                                    _stmt_stack[-1].append(value_263)
                                                                    value_264 = _Cell(value_263)
                                                                    _stmt_stack[-1].append(value_264)
                                                                    value_265 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_264)
                                                                    _stmt_stack[-1].append(value_265)
                                                                    value_266 = _Cell(value_265)
                                                                    _stmt_stack[-1].append(value_266)
                                                                    value_267 = local_t2p_l57_b6d032597d_4.get()
                                                                    _stmt_stack[-1].append(value_267)
                                                                    value_268 = _Cell(value_267)
                                                                    _stmt_stack[-1].append(value_268)
                                                                    value_269 = _roots.keep(_Vector([value_266, value_268], 2))
                                                                    local_t2p_l74_dfd2936577_269 = _roots.bind(_Cell(value_269))
                                                                value_271 = _roots.keep(local_t2p_l74_dfd2936577_269)
                                                                value_272 = value_271
                                                            value_273 = _Cell(value_272)
                                                            _stmt_stack[-1].append(value_273)
                                                            value_274 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_258, value_260, value_262, value_273)
                                                            _stmt_stack[-1].append(value_274)
                                                            value_275 = value_274
                                                        value_238 = value_275
                                                    value_276 = _roots.keep(value_238)
                                                value_277 = _Cell(value_276)
                                                _stmt_stack[-1].append(value_277)
                                                value_278 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_277)
                                                if value_278:
                                                    with _roots.heap.statement_context:
                                                        value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_279)
                                                        raise _Return(value_279)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_280 = _Cell("Object")
                                                                    _stmt_stack[-1].append(value_280)
                                                                    value_281 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_281)
                                                                    value_282 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_280, value_281)
                                                                    _stmt_stack[-1].append(value_282)
                                                                    local_t2p_l75_8904cfc5f1_282 = value_282
                                                                    _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_282)
                                                                with _roots.heap.statement_context:
                                                                    value_284 = local_t2p_l75_8904cfc5f1_282
                                                                    value_285 = _Cell(value_284)
                                                                    _stmt_stack[-1].append(value_285)
                                                                    value_286 = "getPrototypeOf"
                                                                    value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_286,))
                                                                    _stmt_stack[-1].append(value_287)
                                                                    value_288 = _Cell(value_287)
                                                                    _stmt_stack[-1].append(value_288)
                                                                    value_289 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_285, value_288)
                                                                    _stmt_stack[-1].append(value_289)
                                                                    local_t2p_l76_7abea40ec6_289 = value_289
                                                                    _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_289)
                                                                with _roots.heap.statement_context:
                                                                    value_291 = local_t2p_l75_8904cfc5f1_282
                                                                    value_292 = _Cell(value_291)
                                                                    _stmt_stack[-1].append(value_292)
                                                                    value_293 = local_t2p_l76_7abea40ec6_289
                                                                    value_294 = _Cell(value_293)
                                                                    _stmt_stack[-1].append(value_294)
                                                                    value_295 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_292, value_294)
                                                                    _stmt_stack[-1].append(value_295)
                                                                    local_t2p_l77_93acd82ba8_295 = value_295
                                                                    _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_295)
                                                                value_297 = local_t2p_l77_93acd82ba8_295
                                                                value_298 = _Cell(value_297)
                                                                _stmt_stack[-1].append(value_298)
                                                                value_299 = local_t2p_l75_8904cfc5f1_282
                                                                value_300 = _Cell(value_299)
                                                                _stmt_stack[-1].append(value_300)
                                                                value_301 = local_t2p_l76_7abea40ec6_289
                                                                value_302 = _Cell(value_301)
                                                                _stmt_stack[-1].append(value_302)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_303 = local_t2p_l59_1390630493_12.get()
                                                                        _stmt_stack[-1].append(value_303)
                                                                        value_304 = _Cell(value_303)
                                                                        _stmt_stack[-1].append(value_304)
                                                                        value_305 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_304)
                                                                        _stmt_stack[-1].append(value_305)
                                                                        value_306 = _Cell(value_305)
                                                                        _stmt_stack[-1].append(value_306)
                                                                        value_307 = _roots.keep(_Vector([value_306], 1))
                                                                        local_t2p_l78_74f2c69a00_307 = _roots.bind(_Cell(value_307))
                                                                    value_309 = _roots.keep(local_t2p_l78_74f2c69a00_307)
                                                                    value_310 = value_309
                                                                value_311 = _Cell(value_310)
                                                                _stmt_stack[-1].append(value_311)
                                                                value_312 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_298, value_300, value_302, value_311)
                                                                _stmt_stack[-1].append(value_312)
                                                                value_313 = value_312
                                                            local_t2p_l79_e582939d8a_313 = value_313
                                                            _roots.scopes[-1].append(local_t2p_l79_e582939d8a_313)
                                                        with _roots.heap.statement_context:
                                                            value_315 = local_t2p_l59_1390630493_12.get()
                                                            _stmt_stack[-1].append(value_315)
                                                            value_316 = _Cell(value_315)
                                                            _stmt_stack[-1].append(value_316)
                                                            value_317 = local_t2p_l79_e582939d8a_313
                                                            value_318 = _Cell(value_317)
                                                            _stmt_stack[-1].append(value_318)
                                                            value_319 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_316, value_318)
                                                        value_320 = local_t2p_l79_e582939d8a_313
                                                        value_321 = value_320
                                                    value_322 = _roots.keep(value_321)
                                        value_225()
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
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_323():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_324 = local_t2p_l60_9f8a8b22eb_16.get()
                                                        _stmt_stack[-1].append(value_324)
                                                        value_325 = _Cell(value_324)
                                                        _stmt_stack[-1].append(value_325)
                                                        value_326 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_325)
                                                        _stmt_stack[-1].append(value_326)
                                                        value_327 = _Cell(value_326)
                                                        _stmt_stack[-1].append(value_327)
                                                        value_328 = _Cell("committed")
                                                        _stmt_stack[-1].append(value_328)
                                                        value_329 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_327, value_328)
                                                        _stmt_stack[-1].append(value_329)
                                                        local_t2p_l80_57d75c6e32_329 = value_329
                                                        _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_329)
                                                    value_331 = local_t2p_l80_57d75c6e32_329
                                                    value_332 = value_331.tag
                                                    value_333 = value_332 == 0
                                                    value_334 = value_333
                                                    if not value_333:
                                                        value_335 = local_t2p_l80_57d75c6e32_329
                                                        value_336 = value_335.tag
                                                        value_337 = value_336 == 1
                                                        value_334 = value_337
                                                    if value_334:
                                                        value_339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_339)
                                                        value_338 = value_339
                                                    else:
                                                        value_340 = local_t2p_l80_57d75c6e32_329
                                                        value_341 = _Cell(value_340)
                                                        _stmt_stack[-1].append(value_341)
                                                        value_342 = local_t2p_l57_b6d032597d_4.get()
                                                        _stmt_stack[-1].append(value_342)
                                                        value_343 = _Cell(value_342)
                                                        _stmt_stack[-1].append(value_343)
                                                        value_344 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_341, value_343)
                                                        _stmt_stack[-1].append(value_344)
                                                        value_338 = value_344
                                                    value_345 = _roots.keep(value_338)
                                                return value_345
                                            value_346 = _roots.keep(value_323())
                                            local_t2p_l81_ac80d6242e_346 = value_346
                                            _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_346)
                                        _stmt_stack.append([])
                                        try:
                                            value_348 = local_t2p_l61_2f58a2b6a6_69.get()
                                            _stmt_stack[-1].append(value_348)
                                            value_349 = _Cell(value_348)
                                            _stmt_stack[-1].append(value_349)
                                            value_350 = local_t2p_l81_ac80d6242e_346
                                            value_351 = _Cell(value_350)
                                            _stmt_stack[-1].append(value_351)
                                            value_352 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_349, value_351)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_353 = local_t2p_l81_ac80d6242e_346
                                        value_354 = value_353
                                    value_355 = _roots.keep(value_354)
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_356 = local_t2p_l61_2f58a2b6a6_69.get()
                                        _stmt_stack[-1].append(value_356)
                                        value_357 = _Cell(value_356)
                                        _stmt_stack[-1].append(value_357)
                                        value_358 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_357)
                                        _stmt_stack[-1].append(value_358)
                                        local_t2p_l82_620cd159b2_358 = value_358
                                        _roots.scopes[-1].append(local_t2p_l82_620cd159b2_358)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_360 = local_t2p_l82_620cd159b2_358
                                    value_361 = _Cell(value_360)
                                    _stmt_stack[-1].append(value_361)
                                    value_362 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_361)
                                    if value_362:
                                        value_364 = local_t2p_l82_620cd159b2_358
                                        value_363 = value_364
                                    else:
                                        value_365 = local_t2p_l60_9f8a8b22eb_16.get()
                                        _stmt_stack[-1].append(value_365)
                                        value_366 = _Cell(value_365)
                                        _stmt_stack[-1].append(value_366)
                                        value_367 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_366)
                                        _stmt_stack[-1].append(value_367)
                                        value_368 = _Cell(value_367)
                                        _stmt_stack[-1].append(value_368)
                                        value_369 = _Cell("inject")
                                        _stmt_stack[-1].append(value_369)
                                        value_370 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_368, value_369)
                                        _stmt_stack[-1].append(value_370)
                                        value_371 = _Cell(value_370)
                                        _stmt_stack[-1].append(value_371)
                                        value_372 = local_t2p_l57_b6d032597d_4.get()
                                        _stmt_stack[-1].append(value_372)
                                        value_373 = _Cell(value_372)
                                        _stmt_stack[-1].append(value_373)
                                        value_374 = unit_73e301235121.fn_t2p_rt_core_ts_jsIn_394998____501b123f07(state, value_371, value_373)
                                        value_375 = value_374
                                        value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_375,))
                                        _stmt_stack[-1].append(value_376)
                                        value_363 = value_376
                                    value_377 = _roots.keep(value_363)
                                value_378 = _Cell(value_377)
                                _stmt_stack[-1].append(value_378)
                                value_379 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_378)
                                if value_379:
                                    _stmt_stack.append([])
                                    try:
                                        def value_380():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_381 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_381)
                                                    local_t2p_l83_8862fa430a_381 = value_381
                                                    _roots.scopes[-1].append(local_t2p_l83_8862fa430a_381)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_383 = local_t2p_l83_8862fa430a_381
                                                    value_384 = _Cell(value_383)
                                                    _stmt_stack[-1].append(value_384)
                                                    value_385 = _Cell("fiber")
                                                    _stmt_stack[-1].append(value_385)
                                                    value_386 = local_t2p_l60_9f8a8b22eb_16.get()
                                                    _stmt_stack[-1].append(value_386)
                                                    value_387 = _Cell(value_386)
                                                    _stmt_stack[-1].append(value_387)
                                                    value_388 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_387)
                                                    _stmt_stack[-1].append(value_388)
                                                    value_389 = _Cell(value_388)
                                                    _stmt_stack[-1].append(value_389)
                                                    value_390 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_384, value_385, value_389)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_391 = local_t2p_l83_8862fa430a_381
                                                    value_392 = _Cell(value_391)
                                                    _stmt_stack[-1].append(value_392)
                                                    value_393 = _Cell("impl")
                                                    _stmt_stack[-1].append(value_393)
                                                    value_394 = local_t2p_l61_2f58a2b6a6_69.get()
                                                    _stmt_stack[-1].append(value_394)
                                                    value_395 = _Cell(value_394)
                                                    _stmt_stack[-1].append(value_395)
                                                    value_396 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_395)
                                                    _stmt_stack[-1].append(value_396)
                                                    value_397 = _Cell(value_396)
                                                    _stmt_stack[-1].append(value_397)
                                                    value_398 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_392, value_393, value_397)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_399 = local_t2p_l83_8862fa430a_381
                                                value_400 = value_399
                                            return value_400
                                        value_401 = _roots.keep(value_380())
                                        raise _Return(value_401)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_402 = local_t2p_l60_9f8a8b22eb_16.get()
                                _stmt_stack[-1].append(value_402)
                                value_403 = _Cell(value_402)
                                _stmt_stack[-1].append(value_403)
                                value_404 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_403)
                                _stmt_stack[-1].append(value_404)
                                value_405 = _Cell(value_404)
                                _stmt_stack[-1].append(value_405)
                                value_406 = _Cell("runtime")
                                _stmt_stack[-1].append(value_406)
                                value_407 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_405, value_406)
                                _stmt_stack[-1].append(value_407)
                                value_408 = _Cell(value_407)
                                _stmt_stack[-1].append(value_408)
                                value_409 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_408)
                                value_410 = not (value_409)
                                value_411 = value_410
                                value_412 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_411,))
                                _stmt_stack[-1].append(value_412)
                                value_413 = _Cell(value_412)
                                _stmt_stack[-1].append(value_413)
                                value_414 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_413)
                                if value_414:
                                    _stmt_stack.append([])
                                    try:
                                        value_415 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_415)
                                        raise _Return(value_415)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                with _roots.heap.scope_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_416 = local_t2p_l60_9f8a8b22eb_16.get()
                                            _stmt_stack[-1].append(value_416)
                                            value_417 = _Cell(value_416)
                                            _stmt_stack[-1].append(value_417)
                                            value_418 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_417)
                                            _stmt_stack[-1].append(value_418)
                                            value_419 = _Cell(value_418)
                                            _stmt_stack[-1].append(value_419)
                                            value_420 = _Cell("parent")
                                            _stmt_stack[-1].append(value_420)
                                            value_421 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_419, value_420)
                                            _stmt_stack[-1].append(value_421)
                                            value_422 = _Cell(value_421)
                                            _stmt_stack[-1].append(value_422)
                                            value_423 = _Cell("fiber")
                                            _stmt_stack[-1].append(value_423)
                                            value_424 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_422, value_423)
                                            _stmt_stack[-1].append(value_424)
                                            local_t2p_l84_b80febd6a6_424 = value_424
                                            _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_424)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_426 = local_t2p_l60_9f8a8b22eb_16.get()
                                            _stmt_stack[-1].append(value_426)
                                            value_427 = _Cell(value_426)
                                            _stmt_stack[-1].append(value_427)
                                            value_428 = local_t2p_l84_b80febd6a6_424
                                            value_429 = _Cell(value_428)
                                            _stmt_stack[-1].append(value_429)
                                            value_430 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_427, value_429)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_431 = local_t2p_l84_b80febd6a6_424
                                        value_432 = value_431
                                    value_433 = _roots.keep(value_432)
                            except (_Return, _Thrown) as _stmt_error:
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
                        pass
                    except _Break:
                        break
                    try:
                        pass
                    except _Continue:
                        continue
                    except _Break:
                        break
            _stmt_stack.append([])
            try:
                value_434 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_434)
                raise _Return(value_434)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1643_1944bcffca = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1643_1944bcffca(state, local_t2p_l765_375e29e749_0, local_t2p_l766_b9767ceb6a_1, local_t2p_l767_4e0b331f2b_2, local_t2p_l768_78a200b398_3, local_t2p_l769_9461ad846f_4):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1643_1944bcffca"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1643_1944bcffca, unit_73e301235121
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1643_1944bcffca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1643_1944bcffca = True
    with state._heap.frame(state, (local_t2p_l765_375e29e749_0, local_t2p_l766_b9767ceb6a_1, local_t2p_l767_4e0b331f2b_2, local_t2p_l768_78a200b398_3, local_t2p_l769_9461ad846f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l769_9461ad846f_4.get()
                        value_7 = _Cell(value_6)
                        value_8 = local_t2p_l769_9461ad846f_4.get()
                        value_9 = _Cell(value_8)
                        value_10 = _Vector([value_7, value_9], 2)
                        local_t2p_l770_844ab64cac_10 = _roots.bind(_Cell(value_10))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = _roots.keep(local_t2p_l770_844ab64cac_10)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_14)
                _stmt_stack[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__fc3ba81c29 = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__fc3ba81c29(state, local_t2p_l805_7b21692dbc_0, local_t2p_l806_16615175a1_1, local_t2p_l807_11a7516021_2, local_t2p_l808_fcfd6368a8_3):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__fc3ba81c29"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__fc3ba81c29, unit_3d0c4d3b503e, unit_486a33170457, unit_9c1b629d12e9, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__fc3ba81c29:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__fc3ba81c29 = True
    with state._heap.frame(state, (local_t2p_l805_7b21692dbc_0, local_t2p_l806_16615175a1_1, local_t2p_l807_11a7516021_2, local_t2p_l808_fcfd6368a8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("self")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l809_89e6ac0d34_7 = value_7
                _roots.scopes[-1].append(local_t2p_l809_89e6ac0d34_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = local_t2p_l809_89e6ac0d34_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l806_16615175a1_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_12)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_14 = local_t2p_l806_16615175a1_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("ctx")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("fiber")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l810_81e3dd0f30_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l810_81e3dd0f30_20)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_22 = local_t2p_l810_81e3dd0f30_20
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = "effect"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l811_dbc73851c1_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l811_dbc73851c1_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = local_t2p_l810_81e3dd0f30_20
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l811_dbc73851c1_27
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_30, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l812_8be75d12a9_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l812_8be75d12a9_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = local_t2p_l812_8be75d12a9_33
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l810_81e3dd0f30_20
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l811_dbc73851c1_27
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_41 = _Cell("")
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell("")
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l807_11a7516021_2.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l808_fcfd6368a8_3.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l809_89e6ac0d34_7
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l805_7b21692dbc_0.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            def value_51(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6):
                                    return unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_generat_c5b8c9a975(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_52 = capture0.get()
                                    value_53 = _storage._copy_e18b50ad06c684(value_52, True)
                                    value_54 = _Cell(value_53)
                                    value_55 = capture1.get()
                                    value_56 = _storage._copy_e18b50ad06c684(value_55, True)
                                    value_57 = _Cell(value_56)
                                    value_58 = capture2.get()
                                    value_59 = _Cell(value_58)
                                    value_60 = capture3.get()
                                    value_61 = _Cell(value_60)
                                    return value_51(value_54, value_57, value_59, value_61)
                                return _Function(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_generat_c5b8c9a975, invoke, clone, state._function_code(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_generat_c5b8c9a975), (state, capture0, capture1, capture2, capture3,))
                            value_62 = _roots.keep(value_51(value_44, value_46, value_48, value_50))
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_jsGeneratorFunction__23a17afd59(state, value_41, value_42, value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = "ctx.mixin("
                            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_69 = _Cell("JSON")
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(True)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_69, value_70)
                                    _stmt_stack[-1].append(value_71)
                                    local_t2p_l813_c80be2be52_71 = value_71
                                    _roots.scopes[-1].append(local_t2p_l813_c80be2be52_71)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_73 = local_t2p_l813_c80be2be52_71
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = "stringify"
                                    value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_74, value_77)
                                    _stmt_stack[-1].append(value_78)
                                    local_t2p_l814_96e50a172b_78 = value_78
                                    _roots.scopes[-1].append(local_t2p_l814_96e50a172b_78)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_80 = local_t2p_l813_c80be2be52_71
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = local_t2p_l814_96e50a172b_78
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_81, value_83)
                                    _stmt_stack[-1].append(value_84)
                                    local_t2p_l815_2b5c5f8886_84 = value_84
                                    _roots.scopes[-1].append(local_t2p_l815_2b5c5f8886_84)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_86 = local_t2p_l815_2b5c5f8886_84
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = local_t2p_l813_c80be2be52_71
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = local_t2p_l814_96e50a172b_78
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                with _roots.heap.scope_context:
                                    try:
                                        value_92 = local_t2p_l807_11a7516021_2.get()
                                        value_93 = _Cell(value_92)
                                        value_94 = _Vector([value_93], 1)
                                        local_t2p_l816_7a38bb7514_94 = _roots.bind(_Cell(value_94))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_96 = _roots.keep(local_t2p_l816_7a38bb7514_94)
                                    value_97 = value_96
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_87, value_89, value_91, value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = value_99
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = ")"
                            value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_103, value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_68, value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _roots.keep(_Vector([value_65, value_110], 2))
                            local_t2p_l817_3c945fe32a_111 = _roots.bind(_Cell(value_111))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_113 = _roots.keep(local_t2p_l817_3c945fe32a_111)
                        value_114 = value_113
                    value_115 = _Cell(value_114)
                    _stmt_stack[-1].append(value_115)
                    value_116 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_36, value_38, value_40, value_115)
                    _stmt_stack[-1].append(value_116)
                    value_117 = value_116
                _roots.operands[0].append(value_117)
                return value_117
            except (_Return, _Thrown) as _stmt_error:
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
                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_118)
                return value_118
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1817_432dc538ca = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1817_432dc538ca(state, local_t2p_l870_1c97df3b8c_0, local_t2p_l871_93477ab4a2_1, local_t2p_l872_b37558516d_2, local_t2p_l873_0f0d041dcc_3, local_t2p_l874_6b05b47c9c_4, local_t2p_l875_a1e9e482e6_5):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1817_432dc538ca"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1817_432dc538ca, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1817_432dc538ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1817_432dc538ca = True
    with state._heap.frame(state, (local_t2p_l870_1c97df3b8c_0, local_t2p_l871_93477ab4a2_1, local_t2p_l872_b37558516d_2, local_t2p_l873_0f0d041dcc_3, local_t2p_l874_6b05b47c9c_4, local_t2p_l875_a1e9e482e6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l871_93477ab4a2_1.get()
                        local_t2p_l876_47a0f54ff9_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l876_47a0f54ff9_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l876_47a0f54ff9_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "trace"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l877_419d30831f_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l877_419d30831f_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l876_47a0f54ff9_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l877_419d30831f_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l878_8a378dbd45_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l878_8a378dbd45_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l878_8a378dbd45_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l876_47a0f54ff9_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l877_419d30831f_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = local_t2p_l875_a1e9e482e6_5.get()
                            value_29 = _Cell(value_28)
                            value_30 = _Vector([value_29], 1)
                            local_t2p_l879_00509f165a_30 = _roots.bind(_Cell(value_30))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_32 = _roots.keep(local_t2p_l879_00509f165a_30)
                        value_33 = value_32
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = value_35
                _roots.operands[0].append(value_36)
                return value_36
            except (_Return, _Thrown) as _stmt_error:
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
