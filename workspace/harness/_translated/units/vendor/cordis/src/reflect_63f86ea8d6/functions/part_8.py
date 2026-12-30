# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_locate_7473_f934700934 = False
def fn_vendor_cordis_src_reflect_ts_locate_7473_f934700934(state, local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3, local_t2p_l57_b6d032597d_4):
    "Generated function: fn_vendor_cordis_src_reflect_ts_locate_7473_f934700934"
    global _linked_fn_vendor_cordis_src_reflect_ts_locate_7473_f934700934, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_locate_7473_f934700934:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_locate_7473_f934700934 = True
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
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_18 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell("normalizeServiceName")
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell("normalizeServiceName")
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_19, value_20, value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            with _roots.heap.scope_context:
                                try:
                                    value_26 = local_t2p_l57_b6d032597d_4.get()
                                    value_27 = _Cell(value_26)
                                    value_28 = _Vector([value_27], 1)
                                    local_t2p_l61_2f58a2b6a6_28 = _roots.bind(_Cell(value_28))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_30 = _roots.keep(local_t2p_l61_2f58a2b6a6_28)
                                value_31 = value_30
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("normalizeServiceName")
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(True)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_23, value_25, value_32, value_33, value_34)
                            _stmt_stack[-1].append(value_35)
                            local_t2p_l62_b3013a9588_35 = value_35
                            _roots.scopes[-1].append(local_t2p_l62_b3013a9588_35)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_37 = local_t2p_l62_b3013a9588_35
                            local_t2p_l57_b6d032597d_4.value = value_37
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = local_t2p_l62_b3013a9588_35
                        value_39 = value_38
                    value_40 = _roots.keep(value_39)
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l58_6c79e4146d_8.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l56_3eec12e389_3.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("symbols")
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("symbols")
                _stmt_stack[-1].append(value_48)
                value_49 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_46, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("isolate")
                _stmt_stack[-1].append(value_51)
                value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_44, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l57_b6d032597d_4.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_55, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_42, value_59)
            except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l59_1390630493_12.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l56_3eec12e389_3.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("symbols")
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("symbols")
                _stmt_stack[-1].append(value_68)
                value_69 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_66, value_67, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("isolate")
                _stmt_stack[-1].append(value_71)
                value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_70, value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_64, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_62, value_75)
            except (_Return, _Thrown) as _stmt_error:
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
                value_77 = local_t2p_l60_9f8a8b22eb_16.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l56_3eec12e389_3.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("fiber")
                _stmt_stack[-1].append(value_81)
                value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_78, value_83)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_85 = True
                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_85,))
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_87)
                        value_89 = value_88
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_89:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_90 = _Cell("impl")
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell(True)
                                _stmt_stack[-1].append(value_91)
                                value_92 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_90, value_91)
                                _stmt_stack[-1].append(value_92)
                                local_t2p_l63_db453540ac_92 = _roots.bind(_Cell(value_92))
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_94 = local_t2p_l63_db453540ac_92.get()
                                _stmt_stack[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_96)
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_95, value_97)
                            except (_Return, _Thrown) as _stmt_error:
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
                                        value_99 = local_t2p_l60_9f8a8b22eb_16.get()
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = _Cell(value_99)
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100)
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = _Cell(value_101)
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = _Cell("provisions")
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_102, value_103)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = _Cell(value_104)
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_105)
                                        _stmt_stack[-1].append(value_106)
                                        local_t2p_l64_adcd6ff785_106 = _roots.bind(_Cell(value_106))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_108 = local_t2p_l64_adcd6ff785_106.get()
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = _Cell(value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_109, value_110)
                                        local_t2p_l65_f9c133897b_111 = value_111
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_113 = None
                                        try:
                                            try:
                                                def value_115():
                                                    nonlocal local_t2p_l65_f9c133897b_111
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_116 = local_t2p_l65_f9c133897b_111
                                                                value_117 = value_116 >= 0.0
                                                                value_118 = value_117
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_118:
                                                                break
                                                            try:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_119 = local_t2p_l64_adcd6ff785_106.get()
                                                                        _stmt_stack[-1].append(value_119)
                                                                        value_120 = _Cell(value_119)
                                                                        _stmt_stack[-1].append(value_120)
                                                                        value_121 = local_t2p_l65_f9c133897b_111
                                                                        value_122 = _Cell(value_121)
                                                                        _stmt_stack[-1].append(value_122)
                                                                        value_123 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_120, value_122)
                                                                        _stmt_stack[-1].append(value_123)
                                                                        local_t2p_l66_5e235f308e_123 = value_123
                                                                        _roots.scopes[-1].append(local_t2p_l66_5e235f308e_123)
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_125 = local_t2p_l66_5e235f308e_123
                                                                                value_126 = _Cell(value_125)
                                                                                _stmt_stack[-1].append(value_126)
                                                                                value_127 = _Cell("name")
                                                                                _stmt_stack[-1].append(value_127)
                                                                                value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_126, value_127)
                                                                                _stmt_stack[-1].append(value_128)
                                                                                value_129 = _Cell(value_128)
                                                                                _stmt_stack[-1].append(value_129)
                                                                                value_130 = local_t2p_l57_b6d032597d_4.get()
                                                                                _stmt_stack[-1].append(value_130)
                                                                                value_131 = _Cell(value_130)
                                                                                _stmt_stack[-1].append(value_131)
                                                                                value_132 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_129, value_131)
                                                                                value_133 = value_132
                                                                                value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_133,))
                                                                                _stmt_stack[-1].append(value_134)
                                                                                local_t2p_l67_c324e1f797_134 = value_134
                                                                                _roots.scopes[-1].append(local_t2p_l67_c324e1f797_134)
                                                                            value_136 = local_t2p_l67_c324e1f797_134
                                                                            value_137 = _Cell(value_136)
                                                                            _stmt_stack[-1].append(value_137)
                                                                            value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_137)
                                                                            if value_138:
                                                                                value_140 = local_t2p_l66_5e235f308e_123
                                                                                value_141 = _Cell(value_140)
                                                                                _stmt_stack[-1].append(value_141)
                                                                                value_142 = _Cell("ctx")
                                                                                _stmt_stack[-1].append(value_142)
                                                                                value_143 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_141, value_142)
                                                                                _stmt_stack[-1].append(value_143)
                                                                                value_144 = _Cell(value_143)
                                                                                _stmt_stack[-1].append(value_144)
                                                                                value_145 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                                                _stmt_stack[-1].append(value_145)
                                                                                value_146 = _Cell(value_145)
                                                                                _stmt_stack[-1].append(value_146)
                                                                                value_147 = _Cell("symbols")
                                                                                _stmt_stack[-1].append(value_147)
                                                                                value_148 = _Cell("symbols")
                                                                                _stmt_stack[-1].append(value_148)
                                                                                value_149 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_146, value_147, value_148)
                                                                                _stmt_stack[-1].append(value_149)
                                                                                value_150 = _Cell(value_149)
                                                                                _stmt_stack[-1].append(value_150)
                                                                                value_151 = _Cell("isolate")
                                                                                _stmt_stack[-1].append(value_151)
                                                                                value_152 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_150, value_151)
                                                                                _stmt_stack[-1].append(value_152)
                                                                                value_153 = _Cell(value_152)
                                                                                _stmt_stack[-1].append(value_153)
                                                                                value_154 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_144, value_153)
                                                                                _stmt_stack[-1].append(value_154)
                                                                                value_155 = _Cell(value_154)
                                                                                _stmt_stack[-1].append(value_155)
                                                                                value_156 = local_t2p_l57_b6d032597d_4.get()
                                                                                _stmt_stack[-1].append(value_156)
                                                                                value_157 = _Cell(value_156)
                                                                                _stmt_stack[-1].append(value_157)
                                                                                value_158 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_155, value_157)
                                                                                _stmt_stack[-1].append(value_158)
                                                                                value_159 = _Cell(value_158)
                                                                                _stmt_stack[-1].append(value_159)
                                                                                value_160 = local_t2p_l58_6c79e4146d_8.get()
                                                                                _stmt_stack[-1].append(value_160)
                                                                                value_161 = _Cell(value_160)
                                                                                _stmt_stack[-1].append(value_161)
                                                                                value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_161)
                                                                                _stmt_stack[-1].append(value_162)
                                                                                value_163 = _Cell(value_162)
                                                                                _stmt_stack[-1].append(value_163)
                                                                                value_164 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_159, value_163)
                                                                                value_165 = value_164
                                                                                value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_165,))
                                                                                _stmt_stack[-1].append(value_166)
                                                                                value_139 = value_166
                                                                            else:
                                                                                value_167 = local_t2p_l67_c324e1f797_134
                                                                                value_139 = value_167
                                                                            value_168 = _roots.keep(value_139)
                                                                        value_169 = _Cell(value_168)
                                                                        _stmt_stack[-1].append(value_169)
                                                                        value_170 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_169)
                                                                        if value_170:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        try:
                                                                                            value_171 = local_t2p_l66_5e235f308e_123
                                                                                            local_t2p_l68_7c1e8a52bd_171 = value_171
                                                                                            _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_171)
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        with _roots.heap.statement_context:
                                                                                            value_173 = local_t2p_l63_db453540ac_92.get()
                                                                                            _stmt_stack[-1].append(value_173)
                                                                                            value_174 = _Cell(value_173)
                                                                                            _stmt_stack[-1].append(value_174)
                                                                                            value_175 = local_t2p_l68_7c1e8a52bd_171
                                                                                            value_176 = _Cell(value_175)
                                                                                            _stmt_stack[-1].append(value_176)
                                                                                            value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_174, value_176)
                                                                                        value_178 = local_t2p_l68_7c1e8a52bd_171
                                                                                        value_179 = value_178
                                                                                    value_180 = _roots.keep(value_179)
                                                                        else:
                                                                            pass
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_181 = local_t2p_l64_adcd6ff785_106.get()
                                                                    _stmt_stack[-1].append(value_181)
                                                                    value_182 = _Cell(value_181)
                                                                    _stmt_stack[-1].append(value_182)
                                                                    value_183 = local_t2p_l65_f9c133897b_111
                                                                    value_184 = value_183 + 1.0
                                                                    value_185 = _Cell(value_184)
                                                                    _stmt_stack[-1].append(value_185)
                                                                    value_186 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_182, value_185)
                                                                    local_t2p_l65_f9c133897b_111 = value_186
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                                value_115()
                                            except _Thrown as value_114:
                                                if value_114.type_key == "_exception_e18b50ad06c684":
                                                    with _roots.heap.scope_context:
                                                        local_t2p_l69_b7c6e616fa_186 = _roots.bind(_Cell(value_114.value))
                                                        with _roots.heap.statement_context:
                                                            value_188 = None
                                                            try:
                                                                try:
                                                                    def value_190():
                                                                        nonlocal local_t2p_l65_f9c133897b_111
                                                                        with _roots.heap.statement_context:
                                                                            value_191 = local_t2p_l64_adcd6ff785_106.get()
                                                                            _stmt_stack[-1].append(value_191)
                                                                            value_192 = _Cell(value_191)
                                                                            _stmt_stack[-1].append(value_192)
                                                                            value_193 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_192)
                                                                    value_190()
                                                                except _Thrown as value_189:
                                                                    if value_189.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l70_df915044d4_193 = _roots.bind(_Cell(value_189.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_189:
                                                                value_188 = value_189
                                                            if not isinstance(value_188, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_188):
                                                                        pass
                                                                except BaseException as value_189:
                                                                    value_188 = value_189
                                                            if value_188 is not None:
                                                                raise value_188
                                                        with _roots.heap.statement_context:
                                                            value_195 = local_t2p_l69_b7c6e616fa_186.get()
                                                            _stmt_stack[-1].append(value_195)
                                                            raise _Thrown("_exception_e18b50ad06c684", value_195, True)
                                                else:
                                                    raise
                                        except BaseException as value_114:
                                            value_113 = value_114
                                        if not isinstance(value_113, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_113):
                                                    def value_196():
                                                        nonlocal local_t2p_l65_f9c133897b_111
                                                        with _roots.heap.statement_context:
                                                            value_197 = local_t2p_l64_adcd6ff785_106.get()
                                                            _stmt_stack[-1].append(value_197)
                                                            value_198 = _Cell(value_197)
                                                            _stmt_stack[-1].append(value_198)
                                                            value_199 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_198)
                                                    value_196()
                                            except BaseException as value_114:
                                                value_113 = value_114
                                        if value_113 is not None:
                                            raise value_113
                            _stmt_stack.append([])
                            try:
                                value_200 = local_t2p_l63_db453540ac_92.get()
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = _Cell(value_202)
                                _stmt_stack[-1].append(value_203)
                                value_204 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_203)
                                if value_204:
                                    _stmt_stack.append([])
                                    try:
                                        def value_205():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_206 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_206)
                                                    local_t2p_l71_410ee583b3_206 = value_206
                                                    _roots.scopes[-1].append(local_t2p_l71_410ee583b3_206)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_208 = local_t2p_l71_410ee583b3_206
                                                    value_209 = _Cell(value_208)
                                                    _stmt_stack[-1].append(value_209)
                                                    value_210 = _Cell("impl")
                                                    _stmt_stack[-1].append(value_210)
                                                    value_211 = local_t2p_l63_db453540ac_92.get()
                                                    _stmt_stack[-1].append(value_211)
                                                    value_212 = _Cell(value_211)
                                                    _stmt_stack[-1].append(value_212)
                                                    value_213 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_212)
                                                    _stmt_stack[-1].append(value_213)
                                                    value_214 = _Cell(value_213)
                                                    _stmt_stack[-1].append(value_214)
                                                    value_215 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_209, value_210, value_214)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_216 = local_t2p_l71_410ee583b3_206
                                                value_217 = value_216
                                            return value_217
                                        value_218 = _roots.keep(value_205())
                                        raise _Return(value_218)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_219 = local_t2p_l59_1390630493_12.get()
                                        _stmt_stack[-1].append(value_219)
                                        value_220 = _Cell(value_219)
                                        _stmt_stack[-1].append(value_220)
                                        value_221 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_220)
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = _Cell(value_221)
                                        _stmt_stack[-1].append(value_222)
                                        value_223 = local_t2p_l60_9f8a8b22eb_16.get()
                                        _stmt_stack[-1].append(value_223)
                                        value_224 = _Cell(value_223)
                                        _stmt_stack[-1].append(value_224)
                                        value_225 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_224)
                                        _stmt_stack[-1].append(value_225)
                                        value_226 = _Cell(value_225)
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = _Cell("ctx")
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_226, value_227)
                                        _stmt_stack[-1].append(value_228)
                                        value_229 = _Cell(value_228)
                                        _stmt_stack[-1].append(value_229)
                                        value_230 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                        _stmt_stack[-1].append(value_230)
                                        value_231 = _Cell(value_230)
                                        _stmt_stack[-1].append(value_231)
                                        value_232 = _Cell("symbols")
                                        _stmt_stack[-1].append(value_232)
                                        value_233 = _Cell("symbols")
                                        _stmt_stack[-1].append(value_233)
                                        value_234 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_231, value_232, value_233)
                                        _stmt_stack[-1].append(value_234)
                                        value_235 = _Cell(value_234)
                                        _stmt_stack[-1].append(value_235)
                                        value_236 = _Cell("isolate")
                                        _stmt_stack[-1].append(value_236)
                                        value_237 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_235, value_236)
                                        _stmt_stack[-1].append(value_237)
                                        value_238 = _Cell(value_237)
                                        _stmt_stack[-1].append(value_238)
                                        value_239 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_229, value_238)
                                        _stmt_stack[-1].append(value_239)
                                        value_240 = _Cell(value_239)
                                        _stmt_stack[-1].append(value_240)
                                        value_241 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_222, value_240)
                                        value_242 = not (value_241)
                                        value_243 = value_242
                                        value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_243,))
                                        _stmt_stack[-1].append(value_244)
                                        value_245 = _Cell(value_244)
                                        _stmt_stack[-1].append(value_245)
                                        value_246 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_245)
                                        value_247 = value_246
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_247:
                                        break
                                    try:
                                        def value_248():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_249 = local_t2p_l59_1390630493_12.get()
                                                        _stmt_stack[-1].append(value_249)
                                                        value_250 = _Cell(value_249)
                                                        _stmt_stack[-1].append(value_250)
                                                        value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250)
                                                        _stmt_stack[-1].append(value_251)
                                                        value_252 = _Cell(value_251)
                                                        _stmt_stack[-1].append(value_252)
                                                        value_253 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_252)
                                                        value_254 = not (value_253)
                                                        value_255 = value_254
                                                        value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_255,))
                                                        _stmt_stack[-1].append(value_256)
                                                        local_t2p_l72_8a8b358134_256 = value_256
                                                        _roots.scopes[-1].append(local_t2p_l72_8a8b358134_256)
                                                    value_258 = local_t2p_l72_8a8b358134_256
                                                    value_259 = _Cell(value_258)
                                                    _stmt_stack[-1].append(value_259)
                                                    value_260 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_259)
                                                    if value_260:
                                                        value_262 = local_t2p_l72_8a8b358134_256
                                                        value_261 = value_262
                                                    else:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_263 = _Cell("Object")
                                                                _stmt_stack[-1].append(value_263)
                                                                value_264 = _Cell(True)
                                                                _stmt_stack[-1].append(value_264)
                                                                value_265 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_263, value_264)
                                                                _stmt_stack[-1].append(value_265)
                                                                local_t2p_l73_0c46b7f83c_265 = value_265
                                                                _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_265)
                                                            with _roots.heap.statement_context:
                                                                value_267 = local_t2p_l73_0c46b7f83c_265
                                                                value_268 = _Cell(value_267)
                                                                _stmt_stack[-1].append(value_268)
                                                                value_269 = "hasOwn"
                                                                value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_269,))
                                                                _stmt_stack[-1].append(value_270)
                                                                value_271 = _Cell(value_270)
                                                                _stmt_stack[-1].append(value_271)
                                                                value_272 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_268, value_271)
                                                                _stmt_stack[-1].append(value_272)
                                                                local_t2p_l74_dfd2936577_272 = value_272
                                                                _roots.scopes[-1].append(local_t2p_l74_dfd2936577_272)
                                                            with _roots.heap.statement_context:
                                                                value_274 = local_t2p_l73_0c46b7f83c_265
                                                                value_275 = _Cell(value_274)
                                                                _stmt_stack[-1].append(value_275)
                                                                value_276 = local_t2p_l74_dfd2936577_272
                                                                value_277 = _Cell(value_276)
                                                                _stmt_stack[-1].append(value_277)
                                                                value_278 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_275, value_277)
                                                                _stmt_stack[-1].append(value_278)
                                                                local_t2p_l75_8904cfc5f1_278 = value_278
                                                                _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_278)
                                                            value_280 = local_t2p_l75_8904cfc5f1_278
                                                            value_281 = _Cell(value_280)
                                                            _stmt_stack[-1].append(value_281)
                                                            value_282 = local_t2p_l73_0c46b7f83c_265
                                                            value_283 = _Cell(value_282)
                                                            _stmt_stack[-1].append(value_283)
                                                            value_284 = local_t2p_l74_dfd2936577_272
                                                            value_285 = _Cell(value_284)
                                                            _stmt_stack[-1].append(value_285)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_286 = local_t2p_l59_1390630493_12.get()
                                                                    _stmt_stack[-1].append(value_286)
                                                                    value_287 = _Cell(value_286)
                                                                    _stmt_stack[-1].append(value_287)
                                                                    value_288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_287)
                                                                    _stmt_stack[-1].append(value_288)
                                                                    value_289 = _Cell(value_288)
                                                                    _stmt_stack[-1].append(value_289)
                                                                    value_290 = local_t2p_l57_b6d032597d_4.get()
                                                                    _stmt_stack[-1].append(value_290)
                                                                    value_291 = _Cell(value_290)
                                                                    _stmt_stack[-1].append(value_291)
                                                                    value_292 = _roots.keep(_Vector([value_289, value_291], 2))
                                                                    local_t2p_l76_7abea40ec6_292 = _roots.bind(_Cell(value_292))
                                                                value_294 = _roots.keep(local_t2p_l76_7abea40ec6_292)
                                                                value_295 = value_294
                                                            value_296 = _Cell(value_295)
                                                            _stmt_stack[-1].append(value_296)
                                                            value_297 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_281, value_283, value_285, value_296)
                                                            _stmt_stack[-1].append(value_297)
                                                            value_298 = value_297
                                                        value_261 = value_298
                                                    value_299 = _roots.keep(value_261)
                                                value_300 = _Cell(value_299)
                                                _stmt_stack[-1].append(value_300)
                                                value_301 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_300)
                                                if value_301:
                                                    with _roots.heap.statement_context:
                                                        value_302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_302)
                                                        raise _Return(value_302)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_303 = _Cell("Object")
                                                                    _stmt_stack[-1].append(value_303)
                                                                    value_304 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_304)
                                                                    value_305 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_303, value_304)
                                                                    _stmt_stack[-1].append(value_305)
                                                                    local_t2p_l77_93acd82ba8_305 = value_305
                                                                    _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_305)
                                                                with _roots.heap.statement_context:
                                                                    value_307 = local_t2p_l77_93acd82ba8_305
                                                                    value_308 = _Cell(value_307)
                                                                    _stmt_stack[-1].append(value_308)
                                                                    value_309 = "getPrototypeOf"
                                                                    value_310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_309,))
                                                                    _stmt_stack[-1].append(value_310)
                                                                    value_311 = _Cell(value_310)
                                                                    _stmt_stack[-1].append(value_311)
                                                                    value_312 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_308, value_311)
                                                                    _stmt_stack[-1].append(value_312)
                                                                    local_t2p_l78_74f2c69a00_312 = value_312
                                                                    _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_312)
                                                                with _roots.heap.statement_context:
                                                                    value_314 = local_t2p_l77_93acd82ba8_305
                                                                    value_315 = _Cell(value_314)
                                                                    _stmt_stack[-1].append(value_315)
                                                                    value_316 = local_t2p_l78_74f2c69a00_312
                                                                    value_317 = _Cell(value_316)
                                                                    _stmt_stack[-1].append(value_317)
                                                                    value_318 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_315, value_317)
                                                                    _stmt_stack[-1].append(value_318)
                                                                    local_t2p_l79_e582939d8a_318 = value_318
                                                                    _roots.scopes[-1].append(local_t2p_l79_e582939d8a_318)
                                                                value_320 = local_t2p_l79_e582939d8a_318
                                                                value_321 = _Cell(value_320)
                                                                _stmt_stack[-1].append(value_321)
                                                                value_322 = local_t2p_l77_93acd82ba8_305
                                                                value_323 = _Cell(value_322)
                                                                _stmt_stack[-1].append(value_323)
                                                                value_324 = local_t2p_l78_74f2c69a00_312
                                                                value_325 = _Cell(value_324)
                                                                _stmt_stack[-1].append(value_325)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_326 = local_t2p_l59_1390630493_12.get()
                                                                        _stmt_stack[-1].append(value_326)
                                                                        value_327 = _Cell(value_326)
                                                                        _stmt_stack[-1].append(value_327)
                                                                        value_328 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_327)
                                                                        _stmt_stack[-1].append(value_328)
                                                                        value_329 = _Cell(value_328)
                                                                        _stmt_stack[-1].append(value_329)
                                                                        value_330 = _roots.keep(_Vector([value_329], 1))
                                                                        local_t2p_l80_57d75c6e32_330 = _roots.bind(_Cell(value_330))
                                                                    value_332 = _roots.keep(local_t2p_l80_57d75c6e32_330)
                                                                    value_333 = value_332
                                                                value_334 = _Cell(value_333)
                                                                _stmt_stack[-1].append(value_334)
                                                                value_335 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_321, value_323, value_325, value_334)
                                                                _stmt_stack[-1].append(value_335)
                                                                value_336 = value_335
                                                            local_t2p_l81_ac80d6242e_336 = value_336
                                                            _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_336)
                                                        with _roots.heap.statement_context:
                                                            value_338 = local_t2p_l59_1390630493_12.get()
                                                            _stmt_stack[-1].append(value_338)
                                                            value_339 = _Cell(value_338)
                                                            _stmt_stack[-1].append(value_339)
                                                            value_340 = local_t2p_l81_ac80d6242e_336
                                                            value_341 = _Cell(value_340)
                                                            _stmt_stack[-1].append(value_341)
                                                            value_342 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_339, value_341)
                                                        value_343 = local_t2p_l81_ac80d6242e_336
                                                        value_344 = value_343
                                                    value_345 = _roots.keep(value_344)
                                        value_248()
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
                                            def value_346():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_347 = local_t2p_l60_9f8a8b22eb_16.get()
                                                        _stmt_stack[-1].append(value_347)
                                                        value_348 = _Cell(value_347)
                                                        _stmt_stack[-1].append(value_348)
                                                        value_349 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_348)
                                                        _stmt_stack[-1].append(value_349)
                                                        value_350 = _Cell(value_349)
                                                        _stmt_stack[-1].append(value_350)
                                                        value_351 = _Cell("committed")
                                                        _stmt_stack[-1].append(value_351)
                                                        value_352 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_350, value_351)
                                                        _stmt_stack[-1].append(value_352)
                                                        local_t2p_l82_620cd159b2_352 = value_352
                                                        _roots.scopes[-1].append(local_t2p_l82_620cd159b2_352)
                                                    value_354 = local_t2p_l82_620cd159b2_352
                                                    value_355 = value_354.tag
                                                    value_356 = value_355 == 0
                                                    value_357 = value_356
                                                    if not value_356:
                                                        value_358 = local_t2p_l82_620cd159b2_352
                                                        value_359 = value_358.tag
                                                        value_360 = value_359 == 1
                                                        value_357 = value_360
                                                    if value_357:
                                                        value_362 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_362)
                                                        value_361 = value_362
                                                    else:
                                                        value_363 = local_t2p_l82_620cd159b2_352
                                                        value_364 = _Cell(value_363)
                                                        _stmt_stack[-1].append(value_364)
                                                        value_365 = local_t2p_l57_b6d032597d_4.get()
                                                        _stmt_stack[-1].append(value_365)
                                                        value_366 = _Cell(value_365)
                                                        _stmt_stack[-1].append(value_366)
                                                        value_367 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_364, value_366)
                                                        _stmt_stack[-1].append(value_367)
                                                        value_361 = value_367
                                                    value_368 = _roots.keep(value_361)
                                                return value_368
                                            value_369 = _roots.keep(value_346())
                                            local_t2p_l83_8862fa430a_369 = value_369
                                            _roots.scopes[-1].append(local_t2p_l83_8862fa430a_369)
                                        _stmt_stack.append([])
                                        try:
                                            value_371 = local_t2p_l63_db453540ac_92.get()
                                            _stmt_stack[-1].append(value_371)
                                            value_372 = _Cell(value_371)
                                            _stmt_stack[-1].append(value_372)
                                            value_373 = local_t2p_l83_8862fa430a_369
                                            value_374 = _Cell(value_373)
                                            _stmt_stack[-1].append(value_374)
                                            value_375 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_372, value_374)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_376 = local_t2p_l83_8862fa430a_369
                                        value_377 = value_376
                                    value_378 = _roots.keep(value_377)
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_379 = local_t2p_l63_db453540ac_92.get()
                                        _stmt_stack[-1].append(value_379)
                                        value_380 = _Cell(value_379)
                                        _stmt_stack[-1].append(value_380)
                                        value_381 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_380)
                                        _stmt_stack[-1].append(value_381)
                                        local_t2p_l84_b80febd6a6_381 = value_381
                                        _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_381)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_383 = local_t2p_l84_b80febd6a6_381
                                    value_384 = _Cell(value_383)
                                    _stmt_stack[-1].append(value_384)
                                    value_385 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_384)
                                    if value_385:
                                        value_387 = local_t2p_l84_b80febd6a6_381
                                        value_386 = value_387
                                    else:
                                        value_388 = local_t2p_l60_9f8a8b22eb_16.get()
                                        _stmt_stack[-1].append(value_388)
                                        value_389 = _Cell(value_388)
                                        _stmt_stack[-1].append(value_389)
                                        value_390 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_389)
                                        _stmt_stack[-1].append(value_390)
                                        value_391 = _Cell(value_390)
                                        _stmt_stack[-1].append(value_391)
                                        value_392 = _Cell("inject")
                                        _stmt_stack[-1].append(value_392)
                                        value_393 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_391, value_392)
                                        _stmt_stack[-1].append(value_393)
                                        value_394 = _Cell(value_393)
                                        _stmt_stack[-1].append(value_394)
                                        value_395 = local_t2p_l57_b6d032597d_4.get()
                                        _stmt_stack[-1].append(value_395)
                                        value_396 = _Cell(value_395)
                                        _stmt_stack[-1].append(value_396)
                                        value_397 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_394, value_396)
                                        value_398 = value_397
                                        value_399 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_398,))
                                        _stmt_stack[-1].append(value_399)
                                        value_386 = value_399
                                    value_400 = _roots.keep(value_386)
                                value_401 = _Cell(value_400)
                                _stmt_stack[-1].append(value_401)
                                value_402 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_401)
                                if value_402:
                                    _stmt_stack.append([])
                                    try:
                                        def value_403():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_404 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_404)
                                                    local_t2p_l85_d19e62c43f_404 = value_404
                                                    _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_404)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_406 = local_t2p_l85_d19e62c43f_404
                                                    value_407 = _Cell(value_406)
                                                    _stmt_stack[-1].append(value_407)
                                                    value_408 = _Cell("fiber")
                                                    _stmt_stack[-1].append(value_408)
                                                    value_409 = local_t2p_l60_9f8a8b22eb_16.get()
                                                    _stmt_stack[-1].append(value_409)
                                                    value_410 = _Cell(value_409)
                                                    _stmt_stack[-1].append(value_410)
                                                    value_411 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_410)
                                                    _stmt_stack[-1].append(value_411)
                                                    value_412 = _Cell(value_411)
                                                    _stmt_stack[-1].append(value_412)
                                                    value_413 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_407, value_408, value_412)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_414 = local_t2p_l85_d19e62c43f_404
                                                    value_415 = _Cell(value_414)
                                                    _stmt_stack[-1].append(value_415)
                                                    value_416 = _Cell("impl")
                                                    _stmt_stack[-1].append(value_416)
                                                    value_417 = local_t2p_l63_db453540ac_92.get()
                                                    _stmt_stack[-1].append(value_417)
                                                    value_418 = _Cell(value_417)
                                                    _stmt_stack[-1].append(value_418)
                                                    value_419 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_418)
                                                    _stmt_stack[-1].append(value_419)
                                                    value_420 = _Cell(value_419)
                                                    _stmt_stack[-1].append(value_420)
                                                    value_421 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_415, value_416, value_420)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_422 = local_t2p_l85_d19e62c43f_404
                                                value_423 = value_422
                                            return value_423
                                        value_424 = _roots.keep(value_403())
                                        raise _Return(value_424)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                value_425 = local_t2p_l60_9f8a8b22eb_16.get()
                                _stmt_stack[-1].append(value_425)
                                value_426 = _Cell(value_425)
                                _stmt_stack[-1].append(value_426)
                                value_427 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_426)
                                _stmt_stack[-1].append(value_427)
                                value_428 = _Cell(value_427)
                                _stmt_stack[-1].append(value_428)
                                value_429 = _Cell("runtime")
                                _stmt_stack[-1].append(value_429)
                                value_430 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_428, value_429)
                                _stmt_stack[-1].append(value_430)
                                value_431 = _Cell(value_430)
                                _stmt_stack[-1].append(value_431)
                                value_432 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_431)
                                value_433 = not (value_432)
                                value_434 = value_433
                                value_435 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_434,))
                                _stmt_stack[-1].append(value_435)
                                value_436 = _Cell(value_435)
                                _stmt_stack[-1].append(value_436)
                                value_437 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_436)
                                if value_437:
                                    _stmt_stack.append([])
                                    try:
                                        value_438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_438)
                                        raise _Return(value_438)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                            value_439 = local_t2p_l60_9f8a8b22eb_16.get()
                                            _stmt_stack[-1].append(value_439)
                                            value_440 = _Cell(value_439)
                                            _stmt_stack[-1].append(value_440)
                                            value_441 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_440)
                                            _stmt_stack[-1].append(value_441)
                                            value_442 = _Cell(value_441)
                                            _stmt_stack[-1].append(value_442)
                                            value_443 = _Cell("parent")
                                            _stmt_stack[-1].append(value_443)
                                            value_444 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_442, value_443)
                                            _stmt_stack[-1].append(value_444)
                                            value_445 = _Cell(value_444)
                                            _stmt_stack[-1].append(value_445)
                                            value_446 = _Cell("fiber")
                                            _stmt_stack[-1].append(value_446)
                                            value_447 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_445, value_446)
                                            _stmt_stack[-1].append(value_447)
                                            local_t2p_l86_e42fdd540d_447 = value_447
                                            _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_447)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_449 = local_t2p_l60_9f8a8b22eb_16.get()
                                            _stmt_stack[-1].append(value_449)
                                            value_450 = _Cell(value_449)
                                            _stmt_stack[-1].append(value_450)
                                            value_451 = local_t2p_l86_e42fdd540d_447
                                            value_452 = _Cell(value_451)
                                            _stmt_stack[-1].append(value_452)
                                            value_453 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_450, value_452)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_454 = local_t2p_l86_e42fdd540d_447
                                        value_455 = value_454
                                    value_456 = _roots.keep(value_455)
                            except (_Return, _Thrown) as _stmt_error:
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
                value_457 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_457)
                raise _Return(value_457)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__d2f2695081 = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__d2f2695081(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__d2f2695081"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__d2f2695081, unit_232313f05355, unit_5b13a77dc822, unit_5f1acd6a945c, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_abed5a0c2429, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__d2f2695081:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__d2f2695081 = True
    with state._heap.frame(state, (local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l108_d9cd7b3475_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("symbols")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("symbols")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_8, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("original")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_6, value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                if value_20:
                    try:
                        value_21 = local_t2p_l107_4e12ac27c8_2.get()
                        _roots.operands[0].append(value_21)
                        return value_21
                    finally:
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
                value_22 = _Cell("vendor_cordis_src_reflect_ts:4118")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("isSpecialProperty")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                def value_28():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_28()
                    return _Function(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501, invoke, clone, state._function_code(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501), (state, ))
                value_29 = _roots.keep(value_28())
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_22, value_23, value_24, value_25, value_26, value_27, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                with _roots.heap.scope_context:
                    try:
                        value_35 = local_t2p_l108_d9cd7b3475_3.get()
                        value_36 = _Cell(value_35)
                        value_37 = _Vector([value_36], 1)
                        local_t2p_l109_9cb708f1bd_37 = _roots.bind(_Cell(value_37))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = _roots.keep(local_t2p_l109_9cb708f1bd_37)
                    value_40 = value_39
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("isSpecialProperty")
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(True)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_32, value_34, value_41, value_42, value_43)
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
                                value_47 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(True)
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_47, value_48)
                                _stmt_stack[-1].append(value_49)
                                local_t2p_l110_ea352cdc7a_49 = value_49
                                _roots.scopes[-1].append(local_t2p_l110_ea352cdc7a_49)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_51 = local_t2p_l110_ea352cdc7a_49
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = "get"
                                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_52, value_55)
                                _stmt_stack[-1].append(value_56)
                                local_t2p_l111_90fcc95819_56 = value_56
                                _roots.scopes[-1].append(local_t2p_l111_90fcc95819_56)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_58 = local_t2p_l110_ea352cdc7a_49
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = local_t2p_l111_90fcc95819_56
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_59, value_61)
                                _stmt_stack[-1].append(value_62)
                                local_t2p_l112_d2555c70f0_62 = value_62
                                _roots.scopes[-1].append(local_t2p_l112_d2555c70f0_62)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_64 = local_t2p_l112_d2555c70f0_62
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l110_ea352cdc7a_49
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l111_90fcc95819_56
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            with _roots.heap.scope_context:
                                try:
                                    value_70 = local_t2p_l107_4e12ac27c8_2.get()
                                    value_71 = _Cell(value_70)
                                    value_72 = local_t2p_l108_d9cd7b3475_3.get()
                                    value_73 = _Cell(value_72)
                                    value_74 = _Vector([value_71, value_73], 2)
                                    local_t2p_l113_2af19f2002_74 = _roots.bind(_Cell(value_74))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_76 = _roots.keep(local_t2p_l113_2af19f2002_74)
                                value_77 = value_76
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_65, value_67, value_69, value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = value_79
                        _roots.operands[0].append(value_80)
                        return value_80
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_81 = _Cell("Reflect")
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(True)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_81, value_82)
                        _stmt_stack[-1].append(value_83)
                        local_t2p_l114_c1b047f1d0_83 = value_83
                        _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_83)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_85 = local_t2p_l114_c1b047f1d0_83
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = "get"
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_86, value_89)
                        _stmt_stack[-1].append(value_90)
                        local_t2p_l115_7d3eede67d_90 = value_90
                        _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_90)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_92 = local_t2p_l114_c1b047f1d0_83
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = local_t2p_l115_7d3eede67d_90
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_93, value_95)
                        _stmt_stack[-1].append(value_96)
                        local_t2p_l116_1b5eaeac14_96 = value_96
                        _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_96)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_98 = local_t2p_l116_1b5eaeac14_96
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = local_t2p_l114_c1b047f1d0_83
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = local_t2p_l115_7d3eede67d_90
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_104 = local_t2p_l106_ce297db04e_1.get()
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell("ctx")
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_105, value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l106_ce297db04e_1.get()
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell("prefix")
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_110, value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l108_d9cd7b3475_3.get()
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_113, value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = _roots.keep(_Vector([value_108, value_117], 2))
                            local_t2p_l117_eddef7ff3e_118 = _roots.bind(_Cell(value_118))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_120 = _roots.keep(local_t2p_l117_eddef7ff3e_118)
                        value_121 = value_120
                    value_122 = _Cell(value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_99, value_101, value_103, value_122)
                    _stmt_stack[-1].append(value_123)
                    value_124 = value_123
                _roots.operands[0].append(value_124)
                return value_124
            except (_Return, _Thrown) as _stmt_error:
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
                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_125)
                return value_125
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_45_f522da3a7f = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_45_f522da3a7f(state, local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_45_f522da3a7f"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_45_f522da3a7f, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_45_f522da3a7f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_45_f522da3a7f = True
    with state._heap.frame(state, (local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l118_0f6ac37989_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l119_ee62bc8e3f_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l120_83e9545801_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l120_83e9545801_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_vendor_cordis_src_reflect_ts_t2p_method__d2f2695081(state, value_5, value_7, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_49_4b511d5c39 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_49_4b511d5c39(state, local_t2p_l147_f90dc91665_0, local_t2p_l148_6d4368a803_1, local_t2p_l149_a3697c3e83_2):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_49_4b511d5c39"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_49_4b511d5c39, unit_238e0cd6cc14, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_49_4b511d5c39:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_e as unit_238e0cd6cc14
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_49_4b511d5c39 = True
    with state._heap.frame(state, (local_t2p_l147_f90dc91665_0, local_t2p_l148_6d4368a803_1, local_t2p_l149_a3697c3e83_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l147_f90dc91665_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l148_6d4368a803_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l149_a3697c3e83_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l149_a3697c3e83_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_method__c84e9d6efb(state, value_5, value_7, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_13_4224c041da = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_13_4224c041da(state, local_t2p_l504_6040cb87d3_0, local_t2p_l505_c54c4e8bce_1, local_t2p_l506_edb8dfdf9f_2, local_t2p_l507_974132fc1e_3, local_t2p_l508_c00033ee7a_4, local_t2p_l509_30ff9f5cf5_5, local_t2p_l510_f728cb540b_6, local_t2p_l511_fda375da5f_7, local_t2p_l512_06d1e42187_8):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_13_4224c041da"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_13_4224c041da, unit_633a2436f9b6
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_13_4224c041da:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_b as unit_633a2436f9b6
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_13_4224c041da = True
    with state._heap.frame(state, (local_t2p_l504_6040cb87d3_0, local_t2p_l505_c54c4e8bce_1, local_t2p_l506_edb8dfdf9f_2, local_t2p_l507_974132fc1e_3, local_t2p_l508_c00033ee7a_4, local_t2p_l509_30ff9f5cf5_5, local_t2p_l510_f728cb540b_6, local_t2p_l511_fda375da5f_7, local_t2p_l512_06d1e42187_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l504_6040cb87d3_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l505_c54c4e8bce_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l506_edb8dfdf9f_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l507_974132fc1e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l508_c00033ee7a_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l512_06d1e42187_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l509_30ff9f5cf5_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l510_f728cb540b_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_fn_1362_04548a0c8d(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__ac88a55dfe = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__ac88a55dfe(state, local_t2p_l513_e75f8ec5d5_0, local_t2p_l514_a1b60fd3d9_1, local_t2p_l515_5a7553e71f_2, local_t2p_l516_ae30b01bc5_3, local_t2p_l517_0d317d136f_4):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__ac88a55dfe"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__ac88a55dfe, unit_232313f05355, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__ac88a55dfe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__ac88a55dfe = True
    with state._heap.frame(state, (local_t2p_l513_e75f8ec5d5_0, local_t2p_l514_a1b60fd3d9_1, local_t2p_l515_5a7553e71f_2, local_t2p_l516_ae30b01bc5_3, local_t2p_l517_0d317d136f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_6 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                            _stmt_stack[-1].append(value_6)
                            value_7 = _Cell(value_6)
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell("normalizeServiceName")
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell("normalizeServiceName")
                            _stmt_stack[-1].append(value_9)
                            value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_7, value_8, value_9)
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            with _roots.heap.scope_context:
                                try:
                                    value_14 = local_t2p_l515_5a7553e71f_2.get()
                                    value_15 = _Cell(value_14)
                                    value_16 = _Vector([value_15], 1)
                                    local_t2p_l518_0660c091ee_16 = _roots.bind(_Cell(value_16))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_18 = _roots.keep(local_t2p_l518_0660c091ee_16)
                                value_19 = value_18
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell("normalizeServiceName")
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(True)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_11, value_13, value_20, value_21, value_22)
                            _stmt_stack[-1].append(value_23)
                            local_t2p_l519_8cffd8b1b1_23 = value_23
                            _roots.scopes[-1].append(local_t2p_l519_8cffd8b1b1_23)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_25 = local_t2p_l519_8cffd8b1b1_23
                            local_t2p_l515_5a7553e71f_2.value = value_25
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_26 = local_t2p_l519_8cffd8b1b1_23
                        value_27 = value_26
                    value_28 = _roots.keep(value_27)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = local_t2p_l514_a1b60fd3d9_1.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("ctx")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell("fiber")
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_33, value_34)
                        _stmt_stack[-1].append(value_35)
                        local_t2p_l520_24a0ed1c81_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l520_24a0ed1c81_35)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_37 = local_t2p_l520_24a0ed1c81_35
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = "effect"
                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_38, value_41)
                        _stmt_stack[-1].append(value_42)
                        local_t2p_l521_fb7dbd9e24_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l521_fb7dbd9e24_42)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_44 = local_t2p_l520_24a0ed1c81_35
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l521_fb7dbd9e24_42
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_45, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l522_60f1e343f3_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l522_60f1e343f3_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = local_t2p_l522_60f1e343f3_48
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = local_t2p_l520_24a0ed1c81_35
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = local_t2p_l521_fb7dbd9e24_42
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_56 = _Cell("")
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(0.0)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell("")
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(False)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(True)
                            _stmt_stack[-1].append(value_60)
                            value_61 = local_t2p_l513_e75f8ec5d5_0.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = local_t2p_l514_a1b60fd3d9_1.get()
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _roots.keep(local_t2p_l515_5a7553e71f_2)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = local_t2p_l516_ae30b01bc5_3.get()
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = local_t2p_l517_0d317d136f_4.get()
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            def value_71(capture0, capture1, capture2, capture3, capture4):
                                def invoke(argument5, argument6, argument7, argument8):
                                    return fn_vendor_cordis_src_reflect_ts_t2p_call_13_4224c041da(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                def clone():
                                    value_72 = capture0.get()
                                    value_73 = _Cell(value_72)
                                    value_74 = capture1.get()
                                    value_75 = _storage._copy_e18b50ad06c684(value_74, True)
                                    value_76 = _Cell(value_75)
                                    value_77 = capture2.get()
                                    value_78 = _Cell(value_77)
                                    value_79 = capture3.get()
                                    value_80 = _storage._copy_e18b50ad06c684(value_79, True)
                                    value_81 = _Cell(value_80)
                                    value_82 = capture4.get()
                                    value_83 = _storage._copy_e18b50ad06c684(value_82, True)
                                    value_84 = _Cell(value_83)
                                    return value_71(value_73, value_76, value_78, value_81, value_84)
                                return _Function(fn_vendor_cordis_src_reflect_ts_t2p_call_13_4224c041da, invoke, clone, state._function_code(fn_vendor_cordis_src_reflect_ts_t2p_call_13_4224c041da), (state, capture0, capture1, capture2, capture3, capture4,))
                            value_85 = _roots.keep(value_71(value_62, value_64, value_66, value_68, value_70))
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_56, value_57, value_58, value_59, value_60, value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = "ctx.provide("
                            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_92 = _Cell("JSON")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(True)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_92, value_93)
                                    _stmt_stack[-1].append(value_94)
                                    local_t2p_l523_dc52ff6926_94 = value_94
                                    _roots.scopes[-1].append(local_t2p_l523_dc52ff6926_94)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_96 = local_t2p_l523_dc52ff6926_94
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = "stringify"
                                    value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_97, value_100)
                                    _stmt_stack[-1].append(value_101)
                                    local_t2p_l524_fe15ee999e_101 = value_101
                                    _roots.scopes[-1].append(local_t2p_l524_fe15ee999e_101)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_103 = local_t2p_l523_dc52ff6926_94
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = local_t2p_l524_fe15ee999e_101
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_104, value_106)
                                    _stmt_stack[-1].append(value_107)
                                    local_t2p_l525_a3d70e171d_107 = value_107
                                    _roots.scopes[-1].append(local_t2p_l525_a3d70e171d_107)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_109 = local_t2p_l525_a3d70e171d_107
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = local_t2p_l523_dc52ff6926_94
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = local_t2p_l524_fe15ee999e_101
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                with _roots.heap.scope_context:
                                    try:
                                        value_115 = local_t2p_l515_5a7553e71f_2.get()
                                        value_116 = _Cell(value_115)
                                        value_117 = _Vector([value_116], 1)
                                        local_t2p_l526_573d1a5220_117 = _roots.bind(_Cell(value_117))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_119 = _roots.keep(local_t2p_l526_573d1a5220_117)
                                    value_120 = value_119
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_110, value_112, value_114, value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = value_122
                            value_124 = _Cell(value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = ")"
                            value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_126, value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_91, value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = _roots.keep(_Vector([value_88, value_133], 2))
                            local_t2p_l527_e0c5459c24_134 = _roots.bind(_Cell(value_134))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_136 = _roots.keep(local_t2p_l527_e0c5459c24_134)
                        value_137 = value_136
                    value_138 = _Cell(value_137)
                    _stmt_stack[-1].append(value_138)
                    value_139 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_51, value_53, value_55, value_138)
                    _stmt_stack[-1].append(value_139)
                    value_140 = value_139
                _roots.operands[0].append(value_140)
                return value_140
            except (_Return, _Thrown) as _stmt_error:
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
                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_141)
                return value_141
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_863c5cf279 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_16_863c5cf279(state, local_t2p_l631_a651988f89_0, local_t2p_l632_8be0073996_1, local_t2p_l633_e0a42c7c9f_2, local_t2p_l634_a026369f9e_3, local_t2p_l635_82f0ee5a18_4, local_t2p_l636_6650c94c34_5, local_t2p_l637_47b830c661_6):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_16_863c5cf279"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_863c5cf279, unit_e52c2eb7c37a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_863c5cf279:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_3 as unit_e52c2eb7c37a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_863c5cf279 = True
    with state._heap.frame(state, (local_t2p_l631_a651988f89_0, local_t2p_l632_8be0073996_1, local_t2p_l633_e0a42c7c9f_2, local_t2p_l634_a026369f9e_3, local_t2p_l635_82f0ee5a18_4, local_t2p_l636_6650c94c34_5, local_t2p_l637_47b830c661_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l631_a651988f89_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l632_8be0073996_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l633_e0a42c7c9f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l637_47b830c661_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l634_a026369f9e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l635_82f0ee5a18_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_fn_1692_3789df4694(state, value_9, value_11, value_13, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1734_4a889a3026 = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1734_4a889a3026(state, local_t2p_l675_4094721b58_0, local_t2p_l676_0cbaeab165_1, local_t2p_l677_94601467aa_2, local_t2p_l678_6c87c6a3ff_3, local_t2p_l679_59386d15de_4, local_t2p_l680_60d4bff0cf_5, local_t2p_l681_68a5fc9c41_6):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1734_4a889a3026"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1734_4a889a3026, unit_9cf40e83cb9a, unit_a28d0c353178, unit_b692c8740207, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1734_4a889a3026:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1734_4a889a3026 = True
    with state._heap.frame(state, (local_t2p_l675_4094721b58_0, local_t2p_l676_0cbaeab165_1, local_t2p_l677_94601467aa_2, local_t2p_l678_6c87c6a3ff_3, local_t2p_l679_59386d15de_4, local_t2p_l680_60d4bff0cf_5, local_t2p_l681_68a5fc9c41_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("Proxy")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l676_0cbaeab165_1.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = state.global_vendor_cordis_src_reflect_ts_NamespaceHa_b9c0c29c43.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("NamespaceHandler")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l681_68a5fc9c41_6.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l677_94601467aa_2.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _roots.keep(_Vector([value_22, value_26], 2))
                                local_t2p_l682_ba80ab6d2f_27 = _roots.bind(_Cell(value_27))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_29 = _roots.keep(local_t2p_l682_ba80ab6d2f_27)
                            value_30 = value_29
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_20, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _roots.keep(_Vector([value_15, value_33], 2))
                        local_t2p_l683_80b808841d_34 = _roots.bind(_Cell(value_34))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = _roots.keep(local_t2p_l683_80b808841d_34)
                    value_37 = value_36
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_11, value_38)
                _stmt_stack[-1].append(value_39)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_54d00451e6 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_54d00451e6(state, local_t2p_l876_47a0f54ff9_0, local_t2p_l877_419d30831f_1, local_t2p_l878_8a378dbd45_2, local_t2p_l879_00509f165a_3, local_t2p_l880_52670afae0_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_54d00451e6"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_54d00451e6, unit_a28d0c353178, unit_eadacdd80e84
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_54d00451e6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_a as unit_eadacdd80e84
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_54d00451e6 = True
    with state._heap.frame(state, (local_t2p_l876_47a0f54ff9_0, local_t2p_l877_419d30831f_1, local_t2p_l878_8a378dbd45_2, local_t2p_l879_00509f165a_3, local_t2p_l880_52670afae0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l880_52670afae0_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("entries_17914")
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l880_52670afae0_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_7, value_8, value_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l880_52670afae0_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l876_47a0f54ff9_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l877_419d30831f_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l878_8a378dbd45_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l879_00509f165a_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_generat_6528072db3(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture2.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture3.get()
                        value_34 = _Cell(value_33)
                        return value_24(value_27, value_30, value_32, value_34)
                    return _Function(unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_generat_6528072db3, invoke, clone, state._function_code(unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_generat_6528072db3), (state, capture0, capture1, capture2, capture3,))
                value_35 = _roots.keep(value_24(value_17, value_19, value_21, value_23))
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_36)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_301f6c9fe8 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_19_301f6c9fe8(state, local_t2p_l1029_2426763fb3_0, local_t2p_l1030_27ce635381_1, local_t2p_l1031_6529ea265b_2):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_19_301f6c9fe8"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_301f6c9fe8, unit_c5fed1039dd5, unit_e52c2eb7c37a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_301f6c9fe8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_3 as unit_e52c2eb7c37a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_301f6c9fe8 = True
    with state._heap.frame(state, (local_t2p_l1029_2426763fb3_0, local_t2p_l1030_27ce635381_1, local_t2p_l1031_6529ea265b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1029_2426763fb3_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1030_27ce635381_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1031_6529ea265b_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_method__9b6d29ed7b(state, value_5, value_7, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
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
