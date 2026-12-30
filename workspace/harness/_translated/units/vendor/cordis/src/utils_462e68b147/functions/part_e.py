# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_applyTraceabl_5e5e6882aa = False
def fn_vendor_cordis_src_utils_ts_applyTraceabl_5e5e6882aa(state, local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3, local_t2p_l146_e0c98ecf34_4, local_t2p_l147_f90dc91665_5, local_t2p_l148_6d4368a803_6):
    "Generated function: fn_vendor_cordis_src_utils_ts_applyTraceabl_5e5e6882aa"
    global _linked_fn_vendor_cordis_src_utils_ts_applyTraceabl_5e5e6882aa, unit_5b13a77dc822, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_applyTraceabl_5e5e6882aa:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_applyTraceabl_5e5e6882aa = True
    with state._heap.frame(state, (local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3, local_t2p_l146_e0c98ecf34_4, local_t2p_l147_f90dc91665_5, local_t2p_l148_6d4368a803_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l146_e0c98ecf34_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("symbols")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("invoke")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_9, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                value_21 = not (value_20)
                value_22 = value_21
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_24)
                if value_25:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_26 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(True)
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_26, value_27)
                                _stmt_stack[-1].append(value_28)
                                local_t2p_l149_a3697c3e83_28 = value_28
                                _roots.scopes[-1].append(local_t2p_l149_a3697c3e83_28)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_30 = local_t2p_l149_a3697c3e83_28
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = "apply"
                                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_31, value_34)
                                _stmt_stack[-1].append(value_35)
                                local_t2p_l150_e87f8ce08f_35 = value_35
                                _roots.scopes[-1].append(local_t2p_l150_e87f8ce08f_35)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_37 = local_t2p_l149_a3697c3e83_28
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = local_t2p_l150_e87f8ce08f_35
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_38, value_40)
                                _stmt_stack[-1].append(value_41)
                                local_t2p_l151_9fc4f6207a_41 = value_41
                                _roots.scopes[-1].append(local_t2p_l151_9fc4f6207a_41)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = local_t2p_l151_9fc4f6207a_41
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l149_a3697c3e83_28
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l150_e87f8ce08f_35
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            with _roots.heap.scope_context:
                                try:
                                    value_49 = local_t2p_l146_e0c98ecf34_4.get()
                                    value_50 = _Cell(value_49)
                                    value_51 = local_t2p_l147_f90dc91665_5.get()
                                    value_52 = _Cell(value_51)
                                    value_53 = local_t2p_l148_6d4368a803_6.get()
                                    value_54 = _Cell(value_53)
                                    value_55 = _Vector([value_50, value_52, value_54], 3)
                                    local_t2p_l152_3241db987f_55 = _roots.bind(_Cell(value_55))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_57 = _roots.keep(local_t2p_l152_3241db987f_55)
                                value_58 = value_57
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_44, value_46, value_48, value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = value_60
                        _roots.operands[0].append(value_61)
                        return value_61
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_62 = local_t2p_l146_e0c98ecf34_4.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell("symbols")
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_65, value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell("invoke")
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_68, value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_63, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l153_32630c5be0_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l153_32630c5be0_72)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_74 = local_t2p_l153_32630c5be0_72
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = "apply"
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_75, value_78)
                        _stmt_stack[-1].append(value_79)
                        local_t2p_l154_d6377fcd0c_79 = value_79
                        _roots.scopes[-1].append(local_t2p_l154_d6377fcd0c_79)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_81 = local_t2p_l153_32630c5be0_72
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l154_d6377fcd0c_79
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_82, value_84)
                        _stmt_stack[-1].append(value_85)
                        local_t2p_l155_a896252f35_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l155_a896252f35_85)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_87 = local_t2p_l155_a896252f35_85
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = local_t2p_l153_32630c5be0_72
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = local_t2p_l154_d6377fcd0c_79
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    with _roots.heap.scope_context:
                        try:
                            value_93 = local_t2p_l145_0cd52f4c23_3.get()
                            value_94 = _Cell(value_93)
                            value_95 = local_t2p_l148_6d4368a803_6.get()
                            value_96 = _Cell(value_95)
                            value_97 = _Vector([value_94, value_96], 2)
                            local_t2p_l156_cfe87aebb9_97 = _roots.bind(_Cell(value_97))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_99 = _roots.keep(local_t2p_l156_cfe87aebb9_97)
                        value_100 = value_99
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_88, value_90, value_92, value_101)
                    _stmt_stack[-1].append(value_102)
                    value_103 = value_102
                _roots.operands[0].append(value_103)
                return value_103
            except (_Return, _Thrown) as _stmt_error:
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
                value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_104)
                return value_104
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd = False
def fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd, unit_0173f15dd311, unit_2f7f16dcf2c4, unit_5b13a77dc822, unit_5b26a7a07153, unit_5f1acd6a945c, unit_80b983c76c91, unit_8280125bd534, unit_d0abf5c1cfe2, unit_e747652a7159, unit_f286ad9b615e
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_3 as unit_0173f15dd311
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_b as unit_2f7f16dcf2c4
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_c as unit_5b26a7a07153
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_7 as unit_80b983c76c91
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_0 as unit_8280125bd534
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_9 as unit_d0abf5c1cfe2
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_d as unit_e747652a7159
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_8 as unit_f286ad9b615e
        _linked_fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("DisposableList")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("DisposableList_233")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_export_ve_0f5a8bd1c1(state)
                    def clone():
                        return value_5()
                    return _Function(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_export_ve_0f5a8bd1c1, invoke, clone, state._function_code(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_export_ve_0f5a8bd1c1), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("symbols")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("symbols_1175")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return unit_f286ad9b615e.fn_vendor_cordis_src_utils_ts_t2p_export_ve_4259f086ff(state)
                    def clone():
                        return value_14()
                    return _Function(unit_f286ad9b615e.fn_vendor_cordis_src_utils_ts_t2p_export_ve_4259f086ff, invoke, clone, state._function_code(unit_f286ad9b615e.fn_vendor_cordis_src_utils_ts_t2p_export_ve_4259f086ff), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("isConstructor")
                _stmt_stack[-1].append(value_19)
                value_20 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("isConstructor_2661")
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke():
                        return unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_export_ve_218b235a0b(state)
                    def clone():
                        return value_23()
                    return _Function(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_export_ve_218b235a0b, invoke, clone, state._function_code(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_export_ve_218b235a0b), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_19, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("joinPrototype")
                _stmt_stack[-1].append(value_28)
                value_29 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("joinPrototype_3281")
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke():
                        return fn_vendor_cordis_src_utils_ts_t2p_export_ve_9baa14d442(state)
                    def clone():
                        return value_32()
                    return _Function(fn_vendor_cordis_src_utils_ts_t2p_export_ve_9baa14d442, invoke, clone, state._function_code(fn_vendor_cordis_src_utils_ts_t2p_export_ve_9baa14d442), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_28, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("isObject")
                _stmt_stack[-1].append(value_37)
                value_38 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("isObject_3682")
                _stmt_stack[-1].append(value_40)
                def value_41():
                    def invoke():
                        return unit_8280125bd534.fn_vendor_cordis_src_utils_ts_t2p_export_ve_246338ffa7(state)
                    def clone():
                        return value_41()
                    return _Function(unit_8280125bd534.fn_vendor_cordis_src_utils_ts_t2p_export_ve_246338ffa7, invoke, clone, state._function_code(unit_8280125bd534.fn_vendor_cordis_src_utils_ts_t2p_export_ve_246338ffa7), (state, ))
                value_42 = _roots.keep(value_41())
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_37, value_39, value_40, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("getPropertyDescriptor")
                _stmt_stack[-1].append(value_46)
                value_47 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("getPropertyDescriptor_3888")
                _stmt_stack[-1].append(value_49)
                def value_50():
                    def invoke():
                        return unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_export_ve_8014bc52c0(state)
                    def clone():
                        return value_50()
                    return _Function(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_export_ve_8014bc52c0, invoke, clone, state._function_code(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_export_ve_8014bc52c0), (state, ))
                value_51 = _roots.keep(value_50())
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_46, value_48, value_49, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("getTraceable")
                _stmt_stack[-1].append(value_55)
                value_56 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("getTraceable_4220")
                _stmt_stack[-1].append(value_58)
                def value_59():
                    def invoke():
                        return unit_0173f15dd311.fn_vendor_cordis_src_utils_ts_t2p_export_ve_359c1fcfc5(state)
                    def clone():
                        return value_59()
                    return _Function(unit_0173f15dd311.fn_vendor_cordis_src_utils_ts_t2p_export_ve_359c1fcfc5, invoke, clone, state._function_code(unit_0173f15dd311.fn_vendor_cordis_src_utils_ts_t2p_export_ve_359c1fcfc5), (state, ))
                value_60 = _roots.keep(value_59())
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_55, value_57, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("withProps")
                _stmt_stack[-1].append(value_64)
                value_65 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("withProps_4610")
                _stmt_stack[-1].append(value_67)
                def value_68():
                    def invoke():
                        return unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_export_ve_c835d0aceb(state)
                    def clone():
                        return value_68()
                    return _Function(unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_export_ve_c835d0aceb, invoke, clone, state._function_code(unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_export_ve_c835d0aceb), (state, ))
                value_69 = _roots.keep(value_68())
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_64, value_66, value_67, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("createCallable")
                _stmt_stack[-1].append(value_73)
                value_74 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("createCallable_9297")
                _stmt_stack[-1].append(value_76)
                def value_77():
                    def invoke():
                        return unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_export_ve_a6202d405a(state)
                    def clone():
                        return value_77()
                    return _Function(unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_export_ve_a6202d405a, invoke, clone, state._function_code(unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_export_ve_a6202d405a), (state, ))
                value_78 = _roots.keep(value_77())
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_73, value_75, value_76, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("composeError")
                _stmt_stack[-1].append(value_82)
                value_83 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("composeError_10539")
                _stmt_stack[-1].append(value_85)
                def value_86():
                    def invoke():
                        return unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_export_ve_2b88ec87c2(state)
                    def clone():
                        return value_86()
                    return _Function(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_export_ve_2b88ec87c2, invoke, clone, state._function_code(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_export_ve_2b88ec87c2), (state, ))
                value_87 = _roots.keep(value_86())
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_82, value_84, value_85, value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell("buildOuterStack")
                _stmt_stack[-1].append(value_91)
                value_92 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell("buildOuterStack_11094")
                _stmt_stack[-1].append(value_94)
                def value_95():
                    def invoke():
                        return unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_export_ve_3d7c31ec44(state)
                    def clone():
                        return value_95()
                    return _Function(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_export_ve_3d7c31ec44, invoke, clone, state._function_code(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_export_ve_3d7c31ec44), (state, ))
                value_96 = _roots.keep(value_95())
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_91, value_93, value_94, value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell("normalizeServiceName")
                _stmt_stack[-1].append(value_100)
                value_101 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell("normalizeServiceName_11505")
                _stmt_stack[-1].append(value_103)
                def value_104():
                    def invoke():
                        return unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_export_ve_c0b6982db5(state)
                    def clone():
                        return value_104()
                    return _Function(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_export_ve_c0b6982db5, invoke, clone, state._function_code(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_export_ve_c0b6982db5), (state, ))
                value_105 = _roots.keep(value_104())
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_100, value_102, value_103, value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _roots.keep(_Vector([value_9, value_18, value_27, value_36, value_45, value_54, value_63, value_72, value_81, value_90, value_99, value_108], 12))
                local_t2p_l361_5f6d7b4964_109 = _roots.bind(_Cell(value_109))
            except (_Return, _Thrown) as _stmt_error:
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
                value_111 = local_t2p_l361_5f6d7b4964_109
                _roots.operands[0].append(value_111)
                return value_111
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d = False
def fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d(state, local_t2p_l419_2e543eb58d_0, local_t2p_l420_2323411c5e_1):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d, unit_73e301235121, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d = True
    with state._heap.frame(state, (local_t2p_l419_2e543eb58d_0, local_t2p_l420_2323411c5e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = _Cell("values")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(False)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l421_8683cd7679_5 = value_5
                _roots.scopes[-1].append(local_t2p_l421_8683cd7679_5)
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l421_8683cd7679_5
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = _Vector([], 0)
                        local_t2p_l422_e0d8907585_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = _roots.keep(local_t2p_l422_e0d8907585_9)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_13 = local_t2p_l420_2323411c5e_1.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell("map")
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l423_fc274b76e1_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l423_fc274b76e1_16)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_18 = local_t2p_l423_fc274b76e1_16
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = "values"
                                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_19, value_22)
                                _stmt_stack[-1].append(value_23)
                                local_t2p_l424_7b20a309d4_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l424_7b20a309d4_23)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_25 = local_t2p_l423_fc274b76e1_16
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l424_7b20a309d4_23
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_26, value_28)
                                _stmt_stack[-1].append(value_29)
                                local_t2p_l425_ecf64a3b95_29 = value_29
                                _roots.scopes[-1].append(local_t2p_l425_ecf64a3b95_29)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_31 = local_t2p_l425_ecf64a3b95_29
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l423_fc274b76e1_16
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l424_7b20a309d4_23
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            with _roots.heap.scope_context:
                                try:
                                    value_37 = _Vector([], 0)
                                    local_t2p_l426_7af04a8f4d_37 = _roots.bind(_Cell(value_37))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_39 = _roots.keep(local_t2p_l426_7af04a8f4d_37)
                                value_40 = value_39
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_32, value_34, value_36, value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = value_42
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_12, value_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = _roots.keep(local_t2p_l422_e0d8907585_9)
                    value_47 = value_46
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_50)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_52 = local_t2p_l420_2323411c5e_1.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("map")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_53, value_54)
                        _stmt_stack[-1].append(value_55)
                        local_t2p_l427_7597dba74e_55 = value_55
                        _roots.scopes[-1].append(local_t2p_l427_7597dba74e_55)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_57 = local_t2p_l427_7597dba74e_55
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = "clear"
                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_58, value_61)
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l428_bb839307d8_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l428_bb839307d8_62)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_64 = local_t2p_l427_7597dba74e_55
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l428_bb839307d8_62
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_65, value_67)
                        _stmt_stack[-1].append(value_68)
                        local_t2p_l429_566fb868c4_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l429_566fb868c4_68)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = local_t2p_l429_566fb868c4_68
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = local_t2p_l427_7597dba74e_55
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = local_t2p_l428_bb839307d8_62
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    with _roots.heap.scope_context:
                        try:
                            value_76 = _Vector([], 0)
                            local_t2p_l430_688a88d892_76 = _roots.bind(_Cell(value_76))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_78 = _roots.keep(local_t2p_l430_688a88d892_76)
                        value_79 = value_78
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_71, value_73, value_75, value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = value_81
            except (_Return, _Thrown) as _stmt_error:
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
                        value_83 = local_t2p_l421_8683cd7679_5
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84)
                        _stmt_stack[-1].append(value_85)
                        local_t2p_l431_a3c7a6ae7b_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l431_a3c7a6ae7b_85)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_87 = local_t2p_l431_a3c7a6ae7b_85
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = "reverse"
                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_88, value_91)
                        _stmt_stack[-1].append(value_92)
                        local_t2p_l432_a407c87dff_92 = value_92
                        _roots.scopes[-1].append(local_t2p_l432_a407c87dff_92)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_94 = local_t2p_l431_a3c7a6ae7b_85
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = local_t2p_l432_a407c87dff_92
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_95, value_97)
                        _stmt_stack[-1].append(value_98)
                        local_t2p_l433_9754cc4ce1_98 = value_98
                        _roots.scopes[-1].append(local_t2p_l433_9754cc4ce1_98)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_100 = local_t2p_l433_9754cc4ce1_98
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = local_t2p_l431_a3c7a6ae7b_85
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = local_t2p_l432_a407c87dff_92
                    value_105 = _Cell(value_104)
                    _stmt_stack[-1].append(value_105)
                    with _roots.heap.scope_context:
                        try:
                            value_106 = _Vector([], 0)
                            local_t2p_l434_82ee72bd7a_106 = _roots.bind(_Cell(value_106))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_108 = _roots.keep(local_t2p_l434_82ee72bd7a_106)
                        value_109 = value_108
                    value_110 = _Cell(value_109)
                    _stmt_stack[-1].append(value_110)
                    value_111 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_101, value_103, value_105, value_110)
                    _stmt_stack[-1].append(value_111)
                    value_112 = value_111
                _roots.operands[0].append(value_112)
                return value_112
            except (_Return, _Thrown) as _stmt_error:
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
                value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_113)
                return value_113
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_vendor_cordis_src_utils_ts_t2p_call_677__46a9d79df1(state, local_t2p_l435_db9aa165d2_0, local_t2p_l436_f9299e6a57_1, local_t2p_l437_889804e607_2):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_677__46a9d79df1"
    with state._heap.frame(state, (local_t2p_l435_db9aa165d2_0, local_t2p_l436_f9299e6a57_1, local_t2p_l437_889804e607_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l435_db9aa165d2_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l436_f9299e6a57_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712 = False
def fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712(state, local_t2p_l447_55e12650b7_0, local_t2p_l448_5962b1b3fa_1):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712, unit_73e301235121, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712 = True
    with state._heap.frame(state, (local_t2p_l447_55e12650b7_0, local_t2p_l448_5962b1b3fa_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l449_a4336b834a_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_5 = _roots.keep(local_t2p_l449_a4336b834a_3)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = local_t2p_l448_5962b1b3fa_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_6, value_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l449_a4336b834a_3)
                    value_11 = value_10
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_12)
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
            try:
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_14)
                return value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289(state, local_t2p_l522_60f1e343f3_0, local_t2p_l523_dc52ff6926_1, local_t2p_l524_fe15ee999e_2, local_t2p_l525_a3d70e171d_3):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289, unit_309c3ac679f3, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_4 as unit_309c3ac679f3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289 = True
    with state._heap.frame(state, (local_t2p_l522_60f1e343f3_0, local_t2p_l523_dc52ff6926_1, local_t2p_l524_fe15ee999e_2, local_t2p_l525_a3d70e171d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l523_dc52ff6926_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l525_a3d70e171d_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l522_60f1e343f3_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l525_a3d70e171d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l525_a3d70e171d_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_withProps_461_59dcffa41a(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_fn_6438___ded91551dd = False
def fn_vendor_cordis_src_utils_ts_t2p_fn_6438___ded91551dd(state, local_t2p_l572_9c6a68fa26_0, local_t2p_l573_faea95a5e7_1, local_t2p_l574_0796ad2be3_2, local_t2p_l575_47f4bb310b_3, local_t2p_l576_40d0b7954d_4, local_t2p_l577_ad277bd12b_5, local_t2p_l578_3cf192e1e4_6, local_t2p_l579_5663c96628_7, local_t2p_l580_2e3b90f1e5_8, local_t2p_l581_a21ccbd132_9):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_fn_6438___ded91551dd"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_6438___ded91551dd, unit_232313f05355, unit_2f7f16dcf2c4, unit_309c3ac679f3, unit_51fda80c043a, unit_5b13a77dc822, unit_5b26a7a07153, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_ada3219970d7, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e747652a7159, unit_eb829ee37b31, unit_f0446fde00dd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_6438___ded91551dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_b as unit_2f7f16dcf2c4
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_4 as unit_309c3ac679f3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_c as unit_5b26a7a07153
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_a as unit_ada3219970d7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_d as unit_e747652a7159
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_6 as unit_f0446fde00dd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_6438___ded91551dd = True
    with state._heap.frame(state, (local_t2p_l572_9c6a68fa26_0, local_t2p_l573_faea95a5e7_1, local_t2p_l574_0796ad2be3_2, local_t2p_l575_47f4bb310b_3, local_t2p_l576_40d0b7954d_4, local_t2p_l577_ad277bd12b_5, local_t2p_l578_3cf192e1e4_6, local_t2p_l579_5663c96628_7, local_t2p_l580_2e3b90f1e5_8, local_t2p_l581_a21ccbd132_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = _Cell("associated")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l582_9d7e92cd4c_13 = value_13
                _roots.scopes[-1].append(local_t2p_l582_9d7e92cd4c_13)
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = _Cell("shadow")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l583_86a49d153c_17 = _roots.bind(_Cell(value_17))
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = _Cell("innerValue")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l584_57f02854f9_21 = value_21
                _roots.scopes[-1].append(local_t2p_l584_57f02854f9_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = _Cell("desc")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l585_ac66cdd81c_25 = value_25
                _roots.scopes[-1].append(local_t2p_l585_ac66cdd81c_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = _Cell("innerTracker")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(False)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l586_d888c7611e_29 = value_29
                _roots.scopes[-1].append(local_t2p_l586_d888c7611e_29)
            except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l580_2e3b90f1e5_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("symbols")
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("original")
                _stmt_stack[-1].append(value_38)
                value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_32, value_40)
                value_42 = value_41
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_44)
                if value_45:
                    try:
                        value_46 = local_t2p_l579_5663c96628_7.get()
                        _roots.operands[0].append(value_46)
                        return value_46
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
                value_47 = local_t2p_l580_2e3b90f1e5_8.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("symbols")
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("caller")
                _stmt_stack[-1].append(value_54)
                value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_53, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_48, value_56)
                value_58 = value_57
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_60)
                if value_61:
                    _stmt_stack.append([])
                    try:
                        value_62 = local_t2p_l574_0796ad2be3_2.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                        _stmt_stack[-1].append(value_64)
                        _roots.operands[0].append(value_64)
                        return value_64
                    except (_Return, _Thrown) as _stmt_error:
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
                value_65 = local_t2p_l580_2e3b90f1e5_8.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l573_faea95a5e7_1.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell("property")
                _stmt_stack[-1].append(value_69)
                value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_68, value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_66, value_71)
                value_73 = value_72
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_73,))
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_75)
                if value_76:
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l575_47f4bb310b_3.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78)
                        _stmt_stack[-1].append(value_79)
                        _roots.operands[0].append(value_79)
                        return value_79
                    except (_Return, _Thrown) as _stmt_error:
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
                value_80 = local_t2p_l580_2e3b90f1e5_8.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_81)
                value_83 = value_82
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = "symbol"
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_85, value_88)
                value_90 = value_89
                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_90,))
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_92)
                if value_93:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_94 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_94)
                                value_95 = _Cell(True)
                                _stmt_stack[-1].append(value_95)
                                value_96 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_94, value_95)
                                _stmt_stack[-1].append(value_96)
                                local_t2p_l587_ef53ba7415_96 = value_96
                                _roots.scopes[-1].append(local_t2p_l587_ef53ba7415_96)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_98 = local_t2p_l587_ef53ba7415_96
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = "get"
                                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
                                _stmt_stack[-1].append(value_101)
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_99, value_102)
                                _stmt_stack[-1].append(value_103)
                                local_t2p_l588_bc059e6636_103 = value_103
                                _roots.scopes[-1].append(local_t2p_l588_bc059e6636_103)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_105 = local_t2p_l587_ef53ba7415_96
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = local_t2p_l588_bc059e6636_103
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                value_109 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_106, value_108)
                                _stmt_stack[-1].append(value_109)
                                local_t2p_l589_4a5b73129b_109 = value_109
                                _roots.scopes[-1].append(local_t2p_l589_4a5b73129b_109)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_111 = local_t2p_l589_4a5b73129b_109
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = local_t2p_l587_ef53ba7415_96
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = local_t2p_l588_bc059e6636_103
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            with _roots.heap.scope_context:
                                try:
                                    value_117 = local_t2p_l579_5663c96628_7.get()
                                    value_118 = _Cell(value_117)
                                    value_119 = local_t2p_l580_2e3b90f1e5_8.get()
                                    value_120 = _Cell(value_119)
                                    value_121 = local_t2p_l581_a21ccbd132_9.get()
                                    value_122 = _Cell(value_121)
                                    value_123 = _Vector([value_118, value_120, value_122], 3)
                                    local_t2p_l590_c8a82b8591_123 = _roots.bind(_Cell(value_123))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_125 = _roots.keep(local_t2p_l590_c8a82b8591_123)
                                value_126 = value_125
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_112, value_114, value_116, value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = value_128
                        _roots.operands[0].append(value_129)
                        return value_129
                    except (_Return, _Thrown) as _stmt_error:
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
                value_130 = local_t2p_l582_9d7e92cd4c_13
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_132 = local_t2p_l573_faea95a5e7_1.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell("associate")
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_133, value_134)
                        _stmt_stack[-1].append(value_135)
                        local_t2p_l591_f4ccb114d8_135 = value_135
                        _roots.scopes[-1].append(local_t2p_l591_f4ccb114d8_135)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_137 = local_t2p_l591_f4ccb114d8_135
                    value_138 = _Cell(value_137)
                    _stmt_stack[-1].append(value_138)
                    value_139 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_138)
                    if value_139:
                        value_141 = _Cell("vendor_cordis_src_utils_ts:11505")
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell("normalizeServiceName")
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(1.0)
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell("")
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell(True)
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell(True)
                        _stmt_stack[-1].append(value_146)
                        def value_147():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_147()
                            return _Function(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c, invoke, clone, state._function_code(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c), (state, ))
                        value_148 = _roots.keep(value_147())
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_141, value_142, value_143, value_144, value_145, value_146, value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_154 = ""
                                value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_154,))
                                _stmt_stack[-1].append(value_155)
                                value_156 = _Cell(value_155)
                                _stmt_stack[-1].append(value_156)
                                value_157 = local_t2p_l573_faea95a5e7_1.get()
                                _stmt_stack[-1].append(value_157)
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = _Cell("associate")
                                _stmt_stack[-1].append(value_159)
                                value_160 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_158, value_159)
                                _stmt_stack[-1].append(value_160)
                                value_161 = _Cell(value_160)
                                _stmt_stack[-1].append(value_161)
                                value_162 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = _Cell(value_162)
                                _stmt_stack[-1].append(value_163)
                                value_164 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_156, value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = _Cell(value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = ":"
                                value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_166,))
                                _stmt_stack[-1].append(value_167)
                                value_168 = _Cell(value_167)
                                _stmt_stack[-1].append(value_168)
                                value_169 = local_t2p_l580_2e3b90f1e5_8.get()
                                _stmt_stack[-1].append(value_169)
                                value_170 = _Cell(value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell(value_171)
                                _stmt_stack[-1].append(value_172)
                                value_173 = ""
                                value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_173,))
                                _stmt_stack[-1].append(value_174)
                                value_175 = _Cell(value_174)
                                _stmt_stack[-1].append(value_175)
                                value_176 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_172, value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = _Cell(value_176)
                                _stmt_stack[-1].append(value_177)
                                value_178 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_168, value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_165, value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = _Cell(value_180)
                                _stmt_stack[-1].append(value_181)
                                value_182 = _roots.keep(_Vector([value_181], 1))
                                local_t2p_l592_8741627745_182 = _roots.bind(_Cell(value_182))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_184 = _roots.keep(local_t2p_l592_8741627745_182)
                            value_185 = value_184
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = _Cell("normalizeServiceName")
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell(True)
                        _stmt_stack[-1].append(value_188)
                        value_189 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_151, value_153, value_186, value_187, value_188)
                        _stmt_stack[-1].append(value_189)
                        value_140 = value_189
                    else:
                        value_190 = local_t2p_l591_f4ccb114d8_135
                        value_140 = value_190
                    value_191 = _roots.keep(value_140)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_131, value_192)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_194 = local_t2p_l582_9d7e92cd4c_13
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_195)
                        _stmt_stack[-1].append(value_196)
                        local_t2p_l593_49880a0aff_196 = value_196
                        _roots.scopes[-1].append(local_t2p_l593_49880a0aff_196)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_198 = local_t2p_l593_49880a0aff_196
                    value_199 = _Cell(value_198)
                    _stmt_stack[-1].append(value_199)
                    value_200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_199)
                    if value_200:
                        value_202 = local_t2p_l575_47f4bb310b_3.get()
                        _stmt_stack[-1].append(value_202)
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = _Cell("reflect")
                        _stmt_stack[-1].append(value_206)
                        value_207 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_205, value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell("props")
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_208, value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = local_t2p_l582_9d7e92cd4c_13
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_211, value_215)
                        _stmt_stack[-1].append(value_216)
                        value_201 = value_216
                    else:
                        value_217 = local_t2p_l593_49880a0aff_196
                        value_201 = value_217
                    value_218 = _roots.keep(value_201)
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_219)
                if value_220:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_221 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_221)
                                value_222 = _Cell(True)
                                _stmt_stack[-1].append(value_222)
                                value_223 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_221, value_222)
                                _stmt_stack[-1].append(value_223)
                                local_t2p_l594_2eb9e74e20_223 = value_223
                                _roots.scopes[-1].append(local_t2p_l594_2eb9e74e20_223)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_225 = local_t2p_l594_2eb9e74e20_223
                                value_226 = _Cell(value_225)
                                _stmt_stack[-1].append(value_226)
                                value_227 = "get"
                                value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_227,))
                                _stmt_stack[-1].append(value_228)
                                value_229 = _Cell(value_228)
                                _stmt_stack[-1].append(value_229)
                                value_230 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_226, value_229)
                                _stmt_stack[-1].append(value_230)
                                local_t2p_l595_702cd2a90c_230 = value_230
                                _roots.scopes[-1].append(local_t2p_l595_702cd2a90c_230)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_232 = local_t2p_l594_2eb9e74e20_223
                                value_233 = _Cell(value_232)
                                _stmt_stack[-1].append(value_233)
                                value_234 = local_t2p_l595_702cd2a90c_230
                                value_235 = _Cell(value_234)
                                _stmt_stack[-1].append(value_235)
                                value_236 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_233, value_235)
                                _stmt_stack[-1].append(value_236)
                                local_t2p_l596_a29b823e1a_236 = value_236
                                _roots.scopes[-1].append(local_t2p_l596_a29b823e1a_236)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_238 = local_t2p_l596_a29b823e1a_236
                            value_239 = _Cell(value_238)
                            _stmt_stack[-1].append(value_239)
                            value_240 = local_t2p_l594_2eb9e74e20_223
                            value_241 = _Cell(value_240)
                            _stmt_stack[-1].append(value_241)
                            value_242 = local_t2p_l595_702cd2a90c_230
                            value_243 = _Cell(value_242)
                            _stmt_stack[-1].append(value_243)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_244 = local_t2p_l572_9c6a68fa26_0.get()
                                    _stmt_stack[-1].append(value_244)
                                    value_245 = _Cell(value_244)
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = local_t2p_l582_9d7e92cd4c_13
                                    value_247 = _Cell(value_246)
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_247)
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = _Cell(value_248)
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = _Cell("vendor_cordis_src_utils_ts:5118")
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = _Cell("withProp")
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = _Cell("")
                                    _stmt_stack[-1].append(value_253)
                                    value_254 = _Cell(True)
                                    _stmt_stack[-1].append(value_254)
                                    value_255 = _Cell(True)
                                    _stmt_stack[-1].append(value_255)
                                    def value_256():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_256()
                                        return _Function(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193, invoke, clone, state._function_code(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193), (state, ))
                                    value_257 = _roots.keep(value_256())
                                    value_258 = _Cell(value_257)
                                    _stmt_stack[-1].append(value_258)
                                    value_259 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_250, value_251, value_252, value_253, value_254, value_255, value_258)
                                    _stmt_stack[-1].append(value_259)
                                    value_260 = _Cell(value_259)
                                    _stmt_stack[-1].append(value_260)
                                    value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_261)
                                    value_262 = _Cell(value_261)
                                    _stmt_stack[-1].append(value_262)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_263 = local_t2p_l572_9c6a68fa26_0.get()
                                            _stmt_stack[-1].append(value_263)
                                            value_264 = _Cell(value_263)
                                            _stmt_stack[-1].append(value_264)
                                            value_265 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a.get()
                                            _stmt_stack[-1].append(value_265)
                                            value_266 = _Cell(value_265)
                                            _stmt_stack[-1].append(value_266)
                                            value_267 = _Cell("symbols")
                                            _stmt_stack[-1].append(value_267)
                                            value_268 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_266, value_267)
                                            _stmt_stack[-1].append(value_268)
                                            value_269 = _Cell(value_268)
                                            _stmt_stack[-1].append(value_269)
                                            value_270 = _Cell("receiver")
                                            _stmt_stack[-1].append(value_270)
                                            value_271 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_269, value_270)
                                            _stmt_stack[-1].append(value_271)
                                            value_272 = _Cell(value_271)
                                            _stmt_stack[-1].append(value_272)
                                            value_273 = local_t2p_l581_a21ccbd132_9.get()
                                            _stmt_stack[-1].append(value_273)
                                            value_274 = _Cell(value_273)
                                            _stmt_stack[-1].append(value_274)
                                            value_275 = _roots.keep(_Vector([value_264, value_272, value_274], 3))
                                            local_t2p_l597_1c17ea01e4_275 = _roots.bind(_Cell(value_275))
                                        value_277 = _roots.keep(local_t2p_l597_1c17ea01e4_275)
                                        value_278 = value_277
                                    value_279 = _Cell(value_278)
                                    _stmt_stack[-1].append(value_279)
                                    value_280 = _Cell("withProp")
                                    _stmt_stack[-1].append(value_280)
                                    value_281 = _Cell(True)
                                    _stmt_stack[-1].append(value_281)
                                    value_282 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_260, value_262, value_279, value_280, value_281)
                                    _stmt_stack[-1].append(value_282)
                                    value_283 = _Cell(value_282)
                                    _stmt_stack[-1].append(value_283)
                                    value_284 = _roots.keep(_Vector([value_245, value_249, value_283], 3))
                                    local_t2p_l598_9c43c683aa_284 = _roots.bind(_Cell(value_284))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_286 = _roots.keep(local_t2p_l598_9c43c683aa_284)
                                value_287 = value_286
                            value_288 = _Cell(value_287)
                            _stmt_stack[-1].append(value_288)
                            value_289 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_239, value_241, value_243, value_288)
                            _stmt_stack[-1].append(value_289)
                            value_290 = value_289
                        _roots.operands[0].append(value_290)
                        return value_290
                    except (_Return, _Thrown) as _stmt_error:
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
                value_291 = local_t2p_l583_86a49d153c_17.get()
                _stmt_stack[-1].append(value_291)
                value_292 = _Cell(value_291)
                _stmt_stack[-1].append(value_292)
                value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_293)
                value_294 = _Cell(value_293)
                _stmt_stack[-1].append(value_294)
                value_295 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_292, value_294)
            except (_Return, _Thrown) as _stmt_error:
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
                value_296 = local_t2p_l584_57f02854f9_21
                value_297 = _Cell(value_296)
                _stmt_stack[-1].append(value_297)
                value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_298)
                value_299 = _Cell(value_298)
                _stmt_stack[-1].append(value_299)
                value_300 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_297, value_299)
            except (_Return, _Thrown) as _stmt_error:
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
                value_301 = local_t2p_l585_ac66cdd81c_25
                value_302 = _Cell(value_301)
                _stmt_stack[-1].append(value_302)
                value_303 = _Cell("vendor_cordis_src_utils_ts:3888")
                _stmt_stack[-1].append(value_303)
                value_304 = _Cell("getPropertyDescriptor")
                _stmt_stack[-1].append(value_304)
                value_305 = _Cell(2.0)
                _stmt_stack[-1].append(value_305)
                value_306 = _Cell("")
                _stmt_stack[-1].append(value_306)
                value_307 = _Cell(True)
                _stmt_stack[-1].append(value_307)
                value_308 = _Cell(True)
                _stmt_stack[-1].append(value_308)
                def value_309():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_309()
                    return _Function(unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0, invoke, clone, state._function_code(unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0), (state, ))
                value_310 = _roots.keep(value_309())
                value_311 = _Cell(value_310)
                _stmt_stack[-1].append(value_311)
                value_312 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_303, value_304, value_305, value_306, value_307, value_308, value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = _Cell(value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell(value_314)
                _stmt_stack[-1].append(value_315)
                with _roots.heap.scope_context:
                    try:
                        value_316 = local_t2p_l579_5663c96628_7.get()
                        value_317 = _Cell(value_316)
                        value_318 = local_t2p_l580_2e3b90f1e5_8.get()
                        value_319 = _Cell(value_318)
                        value_320 = _Vector([value_317, value_319], 2)
                        local_t2p_l599_5709d435a3_320 = _roots.bind(_Cell(value_320))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_322 = _roots.keep(local_t2p_l599_5709d435a3_320)
                    value_323 = value_322
                value_324 = _Cell(value_323)
                _stmt_stack[-1].append(value_324)
                value_325 = _Cell("getPropertyDescriptor")
                _stmt_stack[-1].append(value_325)
                value_326 = _Cell(True)
                _stmt_stack[-1].append(value_326)
                value_327 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_313, value_315, value_324, value_325, value_326)
                _stmt_stack[-1].append(value_327)
                value_328 = _Cell(value_327)
                _stmt_stack[-1].append(value_328)
                value_329 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_302, value_328)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_330 = local_t2p_l585_ac66cdd81c_25
                        value_331 = _Cell(value_330)
                        _stmt_stack[-1].append(value_331)
                        value_332 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_331)
                        _stmt_stack[-1].append(value_332)
                        local_t2p_l600_fe6a3b0fe8_332 = value_332
                        _roots.scopes[-1].append(local_t2p_l600_fe6a3b0fe8_332)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_334 = local_t2p_l600_fe6a3b0fe8_332
                    value_335 = _Cell(value_334)
                    _stmt_stack[-1].append(value_335)
                    value_336 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_335)
                    if value_336:
                        value_338 = local_t2p_l585_ac66cdd81c_25
                        value_339 = _Cell(value_338)
                        _stmt_stack[-1].append(value_339)
                        value_340 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_339)
                        _stmt_stack[-1].append(value_340)
                        value_341 = _Cell(value_340)
                        _stmt_stack[-1].append(value_341)
                        value_342 = "value"
                        value_343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_342,))
                        _stmt_stack[-1].append(value_343)
                        value_344 = _Cell(value_343)
                        _stmt_stack[-1].append(value_344)
                        value_345 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_341, value_344)
                        value_346 = value_345
                        value_347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_346,))
                        _stmt_stack[-1].append(value_347)
                        value_337 = value_347
                    else:
                        value_348 = local_t2p_l600_fe6a3b0fe8_332
                        value_337 = value_348
                    value_349 = _roots.keep(value_337)
                value_350 = _Cell(value_349)
                _stmt_stack[-1].append(value_350)
                value_351 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_350)
                if value_351:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_352 = local_t2p_l585_ac66cdd81c_25
                                    value_353 = _Cell(value_352)
                                    _stmt_stack[-1].append(value_353)
                                    value_354 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_353)
                                    _stmt_stack[-1].append(value_354)
                                    value_355 = _Cell(value_354)
                                    _stmt_stack[-1].append(value_355)
                                    value_356 = _Cell("value")
                                    _stmt_stack[-1].append(value_356)
                                    value_357 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_355, value_356)
                                    _stmt_stack[-1].append(value_357)
                                    local_t2p_l601_17bd24895f_357 = value_357
                                    _roots.scopes[-1].append(local_t2p_l601_17bd24895f_357)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_359 = local_t2p_l584_57f02854f9_21
                                    value_360 = _Cell(value_359)
                                    _stmt_stack[-1].append(value_360)
                                    value_361 = local_t2p_l601_17bd24895f_357
                                    value_362 = _Cell(value_361)
                                    _stmt_stack[-1].append(value_362)
                                    value_363 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_360, value_362)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_364 = local_t2p_l601_17bd24895f_357
                                value_365 = value_364
                            value_366 = _roots.keep(value_365)
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_367 = _Cell("vendor_cordis_src_utils_ts:5305")
                                    _stmt_stack[-1].append(value_367)
                                    value_368 = _Cell("createShadow")
                                    _stmt_stack[-1].append(value_368)
                                    value_369 = _Cell(4.0)
                                    _stmt_stack[-1].append(value_369)
                                    value_370 = _Cell("")
                                    _stmt_stack[-1].append(value_370)
                                    value_371 = _Cell(True)
                                    _stmt_stack[-1].append(value_371)
                                    value_372 = _Cell(True)
                                    _stmt_stack[-1].append(value_372)
                                    def value_373():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_373()
                                        return _Function(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536, invoke, clone, state._function_code(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536), (state, ))
                                    value_374 = _roots.keep(value_373())
                                    value_375 = _Cell(value_374)
                                    _stmt_stack[-1].append(value_375)
                                    value_376 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_367, value_368, value_369, value_370, value_371, value_372, value_375)
                                    _stmt_stack[-1].append(value_376)
                                    value_377 = _Cell(value_376)
                                    _stmt_stack[-1].append(value_377)
                                    value_378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_378)
                                    value_379 = _Cell(value_378)
                                    _stmt_stack[-1].append(value_379)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_380 = local_t2p_l575_47f4bb310b_3.get()
                                            _stmt_stack[-1].append(value_380)
                                            value_381 = _Cell(value_380)
                                            _stmt_stack[-1].append(value_381)
                                            value_382 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_381)
                                            _stmt_stack[-1].append(value_382)
                                            value_383 = _Cell(value_382)
                                            _stmt_stack[-1].append(value_383)
                                            value_384 = local_t2p_l579_5663c96628_7.get()
                                            _stmt_stack[-1].append(value_384)
                                            value_385 = _Cell(value_384)
                                            _stmt_stack[-1].append(value_385)
                                            value_386 = local_t2p_l573_faea95a5e7_1.get()
                                            _stmt_stack[-1].append(value_386)
                                            value_387 = _Cell(value_386)
                                            _stmt_stack[-1].append(value_387)
                                            value_388 = _Cell("property")
                                            _stmt_stack[-1].append(value_388)
                                            value_389 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_387, value_388)
                                            _stmt_stack[-1].append(value_389)
                                            value_390 = _Cell(value_389)
                                            _stmt_stack[-1].append(value_390)
                                            value_391 = local_t2p_l581_a21ccbd132_9.get()
                                            _stmt_stack[-1].append(value_391)
                                            value_392 = _Cell(value_391)
                                            _stmt_stack[-1].append(value_392)
                                            value_393 = _roots.keep(_Vector([value_383, value_385, value_390, value_392], 4))
                                            local_t2p_l602_35ad8f350d_393 = _roots.bind(_Cell(value_393))
                                        value_395 = _roots.keep(local_t2p_l602_35ad8f350d_393)
                                        value_396 = value_395
                                    value_397 = _Cell(value_396)
                                    _stmt_stack[-1].append(value_397)
                                    value_398 = _Cell("createShadow")
                                    _stmt_stack[-1].append(value_398)
                                    value_399 = _Cell(True)
                                    _stmt_stack[-1].append(value_399)
                                    value_400 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_377, value_379, value_397, value_398, value_399)
                                    _stmt_stack[-1].append(value_400)
                                    local_t2p_l603_659002e41b_400 = value_400
                                    _roots.scopes[-1].append(local_t2p_l603_659002e41b_400)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_402 = local_t2p_l583_86a49d153c_17.get()
                                    _stmt_stack[-1].append(value_402)
                                    value_403 = _Cell(value_402)
                                    _stmt_stack[-1].append(value_403)
                                    value_404 = local_t2p_l603_659002e41b_400
                                    value_405 = _Cell(value_404)
                                    _stmt_stack[-1].append(value_405)
                                    value_406 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_403, value_405)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_407 = local_t2p_l603_659002e41b_400
                                value_408 = value_407
                            value_409 = _roots.keep(value_408)
                    except (_Return, _Thrown) as _stmt_error:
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
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_410 = _Cell("Reflect")
                                            _stmt_stack[-1].append(value_410)
                                            value_411 = _Cell(True)
                                            _stmt_stack[-1].append(value_411)
                                            value_412 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_410, value_411)
                                            _stmt_stack[-1].append(value_412)
                                            local_t2p_l604_5c73495b6a_412 = value_412
                                            _roots.scopes[-1].append(local_t2p_l604_5c73495b6a_412)
                                        with _roots.heap.statement_context:
                                            value_414 = local_t2p_l604_5c73495b6a_412
                                            value_415 = _Cell(value_414)
                                            _stmt_stack[-1].append(value_415)
                                            value_416 = "get"
                                            value_417 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_416,))
                                            _stmt_stack[-1].append(value_417)
                                            value_418 = _Cell(value_417)
                                            _stmt_stack[-1].append(value_418)
                                            value_419 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_415, value_418)
                                            _stmt_stack[-1].append(value_419)
                                            local_t2p_l605_f3210bc4db_419 = value_419
                                            _roots.scopes[-1].append(local_t2p_l605_f3210bc4db_419)
                                        with _roots.heap.statement_context:
                                            value_421 = local_t2p_l604_5c73495b6a_412
                                            value_422 = _Cell(value_421)
                                            _stmt_stack[-1].append(value_422)
                                            value_423 = local_t2p_l605_f3210bc4db_419
                                            value_424 = _Cell(value_423)
                                            _stmt_stack[-1].append(value_424)
                                            value_425 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_422, value_424)
                                            _stmt_stack[-1].append(value_425)
                                            local_t2p_l606_548bfca67e_425 = value_425
                                            _roots.scopes[-1].append(local_t2p_l606_548bfca67e_425)
                                        value_427 = local_t2p_l606_548bfca67e_425
                                        value_428 = _Cell(value_427)
                                        _stmt_stack[-1].append(value_428)
                                        value_429 = local_t2p_l604_5c73495b6a_412
                                        value_430 = _Cell(value_429)
                                        _stmt_stack[-1].append(value_430)
                                        value_431 = local_t2p_l605_f3210bc4db_419
                                        value_432 = _Cell(value_431)
                                        _stmt_stack[-1].append(value_432)
                                        def value_433():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_434 = local_t2p_l579_5663c96628_7.get()
                                                    _stmt_stack[-1].append(value_434)
                                                    value_435 = _Cell(value_434)
                                                    _stmt_stack[-1].append(value_435)
                                                    value_436 = local_t2p_l580_2e3b90f1e5_8.get()
                                                    _stmt_stack[-1].append(value_436)
                                                    value_437 = _Cell(value_436)
                                                    _stmt_stack[-1].append(value_437)
                                                    value_438 = local_t2p_l583_86a49d153c_17.get()
                                                    _stmt_stack[-1].append(value_438)
                                                    value_439 = _Cell(value_438)
                                                    _stmt_stack[-1].append(value_439)
                                                    value_440 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_439)
                                                    _stmt_stack[-1].append(value_440)
                                                    value_441 = _Cell(value_440)
                                                    _stmt_stack[-1].append(value_441)
                                                    value_442 = _roots.keep(_Vector([value_435, value_437, value_441], 3))
                                                    local_t2p_l607_d1388aeabe_442 = _roots.bind(_Cell(value_442))
                                                value_444 = _roots.keep(local_t2p_l607_d1388aeabe_442)
                                                value_445 = value_444
                                            return value_445
                                        value_446 = _roots.keep(value_433())
                                        value_447 = _Cell(value_446)
                                        _stmt_stack[-1].append(value_447)
                                        value_448 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_428, value_430, value_432, value_447)
                                        _stmt_stack[-1].append(value_448)
                                        value_449 = value_448
                                    local_t2p_l608_0813a5c274_449 = value_449
                                    _roots.scopes[-1].append(local_t2p_l608_0813a5c274_449)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_451 = local_t2p_l584_57f02854f9_21
                                    value_452 = _Cell(value_451)
                                    _stmt_stack[-1].append(value_452)
                                    value_453 = local_t2p_l608_0813a5c274_449
                                    value_454 = _Cell(value_453)
                                    _stmt_stack[-1].append(value_454)
                                    value_455 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_452, value_454)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_456 = local_t2p_l608_0813a5c274_449
                                value_457 = value_456
                            value_458 = _roots.keep(value_457)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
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
                value_459 = local_t2p_l586_d888c7611e_29
                value_460 = _Cell(value_459)
                _stmt_stack[-1].append(value_460)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_461 = local_t2p_l584_57f02854f9_21
                        value_462 = _Cell(value_461)
                        _stmt_stack[-1].append(value_462)
                        value_463 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_462)
                        _stmt_stack[-1].append(value_463)
                        local_t2p_l609_8eb6f84026_463 = value_463
                        _roots.scopes[-1].append(local_t2p_l609_8eb6f84026_463)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_465 = local_t2p_l609_8eb6f84026_463
                    value_466 = value_465.tag
                    value_467 = value_466 == 0
                    value_468 = value_467
                    if not value_467:
                        value_469 = local_t2p_l609_8eb6f84026_463
                        value_470 = value_469.tag
                        value_471 = value_470 == 1
                        value_468 = value_471
                    if value_468:
                        value_473 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_473)
                        value_472 = value_473
                    else:
                        value_474 = local_t2p_l609_8eb6f84026_463
                        value_475 = _Cell(value_474)
                        _stmt_stack[-1].append(value_475)
                        value_476 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a.get()
                        _stmt_stack[-1].append(value_476)
                        value_477 = _Cell(value_476)
                        _stmt_stack[-1].append(value_477)
                        value_478 = _Cell("symbols")
                        _stmt_stack[-1].append(value_478)
                        value_479 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_477, value_478)
                        _stmt_stack[-1].append(value_479)
                        value_480 = _Cell(value_479)
                        _stmt_stack[-1].append(value_480)
                        value_481 = _Cell("tracker")
                        _stmt_stack[-1].append(value_481)
                        value_482 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_480, value_481)
                        _stmt_stack[-1].append(value_482)
                        value_483 = _Cell(value_482)
                        _stmt_stack[-1].append(value_483)
                        value_484 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_475, value_483)
                        _stmt_stack[-1].append(value_484)
                        value_472 = value_484
                    value_485 = _roots.keep(value_472)
                value_486 = _Cell(value_485)
                _stmt_stack[-1].append(value_486)
                value_487 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_460, value_486)
            except (_Return, _Thrown) as _stmt_error:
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
                value_488 = local_t2p_l586_d888c7611e_29
                value_489 = _Cell(value_488)
                _stmt_stack[-1].append(value_489)
                value_490 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_489)
                _stmt_stack[-1].append(value_490)
                value_491 = _Cell(value_490)
                _stmt_stack[-1].append(value_491)
                value_492 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_491)
                if value_492:
                    _stmt_stack.append([])
                    try:
                        value_493 = _Cell("vendor_cordis_src_utils_ts:6178")
                        _stmt_stack[-1].append(value_493)
                        value_494 = _Cell("createTraceable")
                        _stmt_stack[-1].append(value_494)
                        value_495 = _Cell(3.0)
                        _stmt_stack[-1].append(value_495)
                        value_496 = _Cell("")
                        _stmt_stack[-1].append(value_496)
                        value_497 = _Cell(True)
                        _stmt_stack[-1].append(value_497)
                        value_498 = _Cell(True)
                        _stmt_stack[-1].append(value_498)
                        def value_499():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_499()
                            return _Function(unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce, invoke, clone, state._function_code(unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce), (state, ))
                        value_500 = _roots.keep(value_499())
                        value_501 = _Cell(value_500)
                        _stmt_stack[-1].append(value_501)
                        value_502 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_493, value_494, value_495, value_496, value_497, value_498, value_501)
                        _stmt_stack[-1].append(value_502)
                        value_503 = _Cell(value_502)
                        _stmt_stack[-1].append(value_503)
                        value_504 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_504)
                        value_505 = _Cell(value_504)
                        _stmt_stack[-1].append(value_505)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_506 = local_t2p_l575_47f4bb310b_3.get()
                                _stmt_stack[-1].append(value_506)
                                value_507 = _Cell(value_506)
                                _stmt_stack[-1].append(value_507)
                                value_508 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_507)
                                _stmt_stack[-1].append(value_508)
                                value_509 = _Cell(value_508)
                                _stmt_stack[-1].append(value_509)
                                value_510 = local_t2p_l584_57f02854f9_21
                                value_511 = _Cell(value_510)
                                _stmt_stack[-1].append(value_511)
                                value_512 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_511)
                                _stmt_stack[-1].append(value_512)
                                value_513 = _Cell(value_512)
                                _stmt_stack[-1].append(value_513)
                                value_514 = local_t2p_l586_d888c7611e_29
                                value_515 = _Cell(value_514)
                                _stmt_stack[-1].append(value_515)
                                value_516 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_515)
                                _stmt_stack[-1].append(value_516)
                                value_517 = _Cell(value_516)
                                _stmt_stack[-1].append(value_517)
                                value_518 = _roots.keep(_Vector([value_509, value_513, value_517], 3))
                                local_t2p_l610_8fcb7e5587_518 = _roots.bind(_Cell(value_518))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_520 = _roots.keep(local_t2p_l610_8fcb7e5587_518)
                            value_521 = value_520
                        value_522 = _Cell(value_521)
                        _stmt_stack[-1].append(value_522)
                        value_523 = _Cell("createTraceable")
                        _stmt_stack[-1].append(value_523)
                        value_524 = _Cell(True)
                        _stmt_stack[-1].append(value_524)
                        value_525 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_503, value_505, value_522, value_523, value_524)
                        _stmt_stack[-1].append(value_525)
                        _roots.operands[0].append(value_525)
                        return value_525
                    except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_526 = local_t2p_l573_faea95a5e7_1.get()
                                _stmt_stack[-1].append(value_526)
                                value_527 = _Cell(value_526)
                                _stmt_stack[-1].append(value_527)
                                value_528 = _Cell("noShadow")
                                _stmt_stack[-1].append(value_528)
                                value_529 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_527, value_528)
                                _stmt_stack[-1].append(value_529)
                                value_530 = _Cell(value_529)
                                _stmt_stack[-1].append(value_530)
                                value_531 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_530)
                                value_532 = not (value_531)
                                value_533 = value_532
                                value_534 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_533,))
                                _stmt_stack[-1].append(value_534)
                                local_t2p_l611_023b6f0a0f_534 = value_534
                                _roots.scopes[-1].append(local_t2p_l611_023b6f0a0f_534)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_536 = local_t2p_l611_023b6f0a0f_534
                            value_537 = _Cell(value_536)
                            _stmt_stack[-1].append(value_537)
                            value_538 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_537)
                            if value_538:
                                value_540 = local_t2p_l584_57f02854f9_21
                                value_541 = _Cell(value_540)
                                _stmt_stack[-1].append(value_541)
                                value_542 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_541)
                                _stmt_stack[-1].append(value_542)
                                value_543 = _Cell(value_542)
                                _stmt_stack[-1].append(value_543)
                                value_544 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_543)
                                value_545 = value_544
                                value_546 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_545,))
                                _stmt_stack[-1].append(value_546)
                                value_547 = _Cell(value_546)
                                _stmt_stack[-1].append(value_547)
                                value_548 = "function"
                                value_549 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_548,))
                                _stmt_stack[-1].append(value_549)
                                value_550 = _Cell(value_549)
                                _stmt_stack[-1].append(value_550)
                                value_551 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_547, value_550)
                                value_552 = value_551
                                value_553 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_552,))
                                _stmt_stack[-1].append(value_553)
                                value_539 = value_553
                            else:
                                value_554 = local_t2p_l611_023b6f0a0f_534
                                value_539 = value_554
                            value_555 = _roots.keep(value_539)
                        value_556 = _Cell(value_555)
                        _stmt_stack[-1].append(value_556)
                        value_557 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_556)
                        if value_557:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_558 = local_t2p_l583_86a49d153c_17.get()
                                            _stmt_stack[-1].append(value_558)
                                            value_559 = _Cell(value_558)
                                            _stmt_stack[-1].append(value_559)
                                            value_560 = _Cell("shadow")
                                            _stmt_stack[-1].append(value_560)
                                            value_561 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_559, value_560)
                                            _stmt_stack[-1].append(value_561)
                                            local_t2p_l612_762577214f_561 = value_561
                                            _roots.scopes[-1].append(local_t2p_l612_762577214f_561)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_563 = local_t2p_l612_762577214f_561
                                        value_564 = value_563.tag
                                        value_565 = value_564 == 0
                                        value_566 = value_565
                                        if not value_565:
                                            value_567 = local_t2p_l612_762577214f_561
                                            value_568 = value_567.tag
                                            value_569 = value_568 == 1
                                            value_566 = value_569
                                        if value_566:
                                            def value_571():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_572 = _Cell("vendor_cordis_src_utils_ts:5305")
                                                        _stmt_stack[-1].append(value_572)
                                                        value_573 = _Cell("createShadow")
                                                        _stmt_stack[-1].append(value_573)
                                                        value_574 = _Cell(4.0)
                                                        _stmt_stack[-1].append(value_574)
                                                        value_575 = _Cell("")
                                                        _stmt_stack[-1].append(value_575)
                                                        value_576 = _Cell(True)
                                                        _stmt_stack[-1].append(value_576)
                                                        value_577 = _Cell(True)
                                                        _stmt_stack[-1].append(value_577)
                                                        def value_578():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_578()
                                                            return _Function(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536, invoke, clone, state._function_code(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536), (state, ))
                                                        value_579 = _roots.keep(value_578())
                                                        value_580 = _Cell(value_579)
                                                        _stmt_stack[-1].append(value_580)
                                                        value_581 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_572, value_573, value_574, value_575, value_576, value_577, value_580)
                                                        _stmt_stack[-1].append(value_581)
                                                        value_582 = _Cell(value_581)
                                                        _stmt_stack[-1].append(value_582)
                                                        value_583 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_583)
                                                        value_584 = _Cell(value_583)
                                                        _stmt_stack[-1].append(value_584)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_585 = local_t2p_l575_47f4bb310b_3.get()
                                                                _stmt_stack[-1].append(value_585)
                                                                value_586 = _Cell(value_585)
                                                                _stmt_stack[-1].append(value_586)
                                                                value_587 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_586)
                                                                _stmt_stack[-1].append(value_587)
                                                                value_588 = _Cell(value_587)
                                                                _stmt_stack[-1].append(value_588)
                                                                value_589 = local_t2p_l579_5663c96628_7.get()
                                                                _stmt_stack[-1].append(value_589)
                                                                value_590 = _Cell(value_589)
                                                                _stmt_stack[-1].append(value_590)
                                                                value_591 = local_t2p_l573_faea95a5e7_1.get()
                                                                _stmt_stack[-1].append(value_591)
                                                                value_592 = _Cell(value_591)
                                                                _stmt_stack[-1].append(value_592)
                                                                value_593 = _Cell("property")
                                                                _stmt_stack[-1].append(value_593)
                                                                value_594 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_592, value_593)
                                                                _stmt_stack[-1].append(value_594)
                                                                value_595 = _Cell(value_594)
                                                                _stmt_stack[-1].append(value_595)
                                                                value_596 = local_t2p_l581_a21ccbd132_9.get()
                                                                _stmt_stack[-1].append(value_596)
                                                                value_597 = _Cell(value_596)
                                                                _stmt_stack[-1].append(value_597)
                                                                value_598 = _roots.keep(_Vector([value_588, value_590, value_595, value_597], 4))
                                                                local_t2p_l613_d8b1291d46_598 = _roots.bind(_Cell(value_598))
                                                            value_600 = _roots.keep(local_t2p_l613_d8b1291d46_598)
                                                            value_601 = value_600
                                                        value_602 = _Cell(value_601)
                                                        _stmt_stack[-1].append(value_602)
                                                        value_603 = _Cell("createShadow")
                                                        _stmt_stack[-1].append(value_603)
                                                        value_604 = _Cell(True)
                                                        _stmt_stack[-1].append(value_604)
                                                        value_605 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_582, value_584, value_602, value_603, value_604)
                                                        _stmt_stack[-1].append(value_605)
                                                        local_t2p_l614_a15f3c9119_605 = value_605
                                                        _roots.scopes[-1].append(local_t2p_l614_a15f3c9119_605)
                                                    with _roots.heap.statement_context:
                                                        value_607 = local_t2p_l583_86a49d153c_17.get()
                                                        _stmt_stack[-1].append(value_607)
                                                        value_608 = _Cell(value_607)
                                                        _stmt_stack[-1].append(value_608)
                                                        value_609 = local_t2p_l614_a15f3c9119_605
                                                        value_610 = _Cell(value_609)
                                                        _stmt_stack[-1].append(value_610)
                                                        value_611 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_608, value_610)
                                                    value_612 = local_t2p_l614_a15f3c9119_605
                                                    value_613 = value_612
                                                return value_613
                                            value_614 = _roots.keep(value_571())
                                            value_570 = value_614
                                        else:
                                            value_615 = local_t2p_l612_762577214f_561
                                            value_570 = value_615
                                        value_616 = _roots.keep(value_570)
                                    value_617 = _roots.keep(value_616)
                            _stmt_stack.append([])
                            try:
                                value_618 = _Cell("vendor_cordis_src_utils_ts:5693")
                                _stmt_stack[-1].append(value_618)
                                value_619 = _Cell("createShadowMethod")
                                _stmt_stack[-1].append(value_619)
                                value_620 = _Cell(4.0)
                                _stmt_stack[-1].append(value_620)
                                value_621 = _Cell("")
                                _stmt_stack[-1].append(value_621)
                                value_622 = _Cell(True)
                                _stmt_stack[-1].append(value_622)
                                value_623 = _Cell(True)
                                _stmt_stack[-1].append(value_623)
                                def value_624():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_vend_bb7b437820(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_624()
                                    return _Function(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_vend_bb7b437820, invoke, clone, state._function_code(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_vend_bb7b437820), (state, ))
                                value_625 = _roots.keep(value_624())
                                value_626 = _Cell(value_625)
                                _stmt_stack[-1].append(value_626)
                                value_627 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_618, value_619, value_620, value_621, value_622, value_623, value_626)
                                _stmt_stack[-1].append(value_627)
                                value_628 = _Cell(value_627)
                                _stmt_stack[-1].append(value_628)
                                value_629 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_629)
                                value_630 = _Cell(value_629)
                                _stmt_stack[-1].append(value_630)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_631 = local_t2p_l575_47f4bb310b_3.get()
                                        _stmt_stack[-1].append(value_631)
                                        value_632 = _Cell(value_631)
                                        _stmt_stack[-1].append(value_632)
                                        value_633 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_632)
                                        _stmt_stack[-1].append(value_633)
                                        value_634 = _Cell(value_633)
                                        _stmt_stack[-1].append(value_634)
                                        value_635 = local_t2p_l584_57f02854f9_21
                                        value_636 = _Cell(value_635)
                                        _stmt_stack[-1].append(value_636)
                                        value_637 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_636)
                                        _stmt_stack[-1].append(value_637)
                                        value_638 = _Cell(value_637)
                                        _stmt_stack[-1].append(value_638)
                                        value_639 = local_t2p_l581_a21ccbd132_9.get()
                                        _stmt_stack[-1].append(value_639)
                                        value_640 = _Cell(value_639)
                                        _stmt_stack[-1].append(value_640)
                                        value_641 = local_t2p_l583_86a49d153c_17.get()
                                        _stmt_stack[-1].append(value_641)
                                        value_642 = _Cell(value_641)
                                        _stmt_stack[-1].append(value_642)
                                        value_643 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_642)
                                        _stmt_stack[-1].append(value_643)
                                        value_644 = _Cell(value_643)
                                        _stmt_stack[-1].append(value_644)
                                        value_645 = _roots.keep(_Vector([value_634, value_638, value_640, value_644], 4))
                                        local_t2p_l615_35d3ad9da5_645 = _roots.bind(_Cell(value_645))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_647 = _roots.keep(local_t2p_l615_35d3ad9da5_645)
                                    value_648 = value_647
                                value_649 = _Cell(value_648)
                                _stmt_stack[-1].append(value_649)
                                value_650 = _Cell("createShadowMethod")
                                _stmt_stack[-1].append(value_650)
                                value_651 = _Cell(True)
                                _stmt_stack[-1].append(value_651)
                                value_652 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_628, value_630, value_649, value_650, value_651)
                                _stmt_stack[-1].append(value_652)
                                _roots.operands[0].append(value_652)
                                return value_652
                            except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_653 = local_t2p_l584_57f02854f9_21
                                value_654 = _Cell(value_653)
                                _stmt_stack[-1].append(value_654)
                                value_655 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_654)
                                _stmt_stack[-1].append(value_655)
                                _roots.operands[0].append(value_655)
                                return value_655
                            except (_Return, _Thrown) as _stmt_error:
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
                value_656 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_656)
                return value_656
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_c541408df2 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_c541408df2(state, local_t2p_l660_4f8a1c8e3f_0, local_t2p_l661_e945fede9b_1, local_t2p_l662_a458eb8ed8_2, local_t2p_l663_97fcd78a94_3):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_c541408df2"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_c541408df2, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_c541408df2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_c541408df2 = True
    with state._heap.frame(state, (local_t2p_l660_4f8a1c8e3f_0, local_t2p_l661_e945fede9b_1, local_t2p_l662_a458eb8ed8_2, local_t2p_l663_97fcd78a94_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l661_e945fede9b_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l663_97fcd78a94_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l660_4f8a1c8e3f_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l663_97fcd78a94_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l663_97fcd78a94_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l663_97fcd78a94_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l663_97fcd78a94_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn_vendor_cordis_src_utils_ts_applyTraceabl_5e5e6882aa(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_9baa14d442 = False
def fn_vendor_cordis_src_utils_ts_t2p_export_ve_9baa14d442(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_export_ve_9baa14d442"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_9baa14d442, unit_0173f15dd311, unit_8bbb157562b1
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_9baa14d442:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_3 as unit_0173f15dd311
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_9baa14d442 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cordis_src_utils_ts:3281")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("joinPrototype")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_0173f15dd311.fn_vendor_cordis_src_utils_ts_t2p_call_vend_3fb6d88e85(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_0173f15dd311.fn_vendor_cordis_src_utils_ts_t2p_call_vend_3fb6d88e85, invoke, clone, state._function_code(unit_0173f15dd311.fn_vendor_cordis_src_utils_ts_t2p_call_vend_3fb6d88e85), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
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
