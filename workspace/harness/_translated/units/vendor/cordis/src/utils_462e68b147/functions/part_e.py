# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd = False
def fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd, unit_0173f15dd311, unit_5b13a77dc822, unit_5f1acd6a945c, unit_6411b0b63bec, unit_80b983c76c91, unit_8280125bd534, unit_b350aa6fa179, unit_e747652a7159, unit_f286ad9b615e
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_3 as unit_0173f15dd311
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_f as unit_6411b0b63bec
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_7 as unit_80b983c76c91
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_0 as unit_8280125bd534
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_5 as unit_b350aa6fa179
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
                value_76 = _Cell("createCallable_8991")
                _stmt_stack[-1].append(value_76)
                def value_77():
                    def invoke():
                        return unit_b350aa6fa179.fn_vendor_cordis_src_utils_ts_t2p_export_ve_9d2bb2bf68(state)
                    def clone():
                        return value_77()
                    return _Function(unit_b350aa6fa179.fn_vendor_cordis_src_utils_ts_t2p_export_ve_9d2bb2bf68, invoke, clone, state._function_code(unit_b350aa6fa179.fn_vendor_cordis_src_utils_ts_t2p_export_ve_9d2bb2bf68), (state, ))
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
                value_85 = _Cell("composeError_10233")
                _stmt_stack[-1].append(value_85)
                def value_86():
                    def invoke():
                        return unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_export_ve_c4862e6923(state)
                    def clone():
                        return value_86()
                    return _Function(unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_export_ve_c4862e6923, invoke, clone, state._function_code(unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_export_ve_c4862e6923), (state, ))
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
                value_94 = _Cell("buildOuterStack_10788")
                _stmt_stack[-1].append(value_94)
                def value_95():
                    def invoke():
                        return unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_export_ve_636d492546(state)
                    def clone():
                        return value_95()
                    return _Function(unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_export_ve_636d492546, invoke, clone, state._function_code(unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_export_ve_636d492546), (state, ))
                value_96 = _roots.keep(value_95())
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_91, value_93, value_94, value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _roots.keep(_Vector([value_9, value_18, value_27, value_36, value_45, value_54, value_63, value_72, value_81, value_90, value_99], 11))
                local_t2p_l349_5e2d6d5316_100 = _roots.bind(_Cell(value_100))
            except (_Return, _Thrown) as _stmt_error:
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
                value_102 = local_t2p_l349_5e2d6d5316_100
                _roots.operands[0].append(value_102)
                return value_102
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d = False
def fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d(state, local_t2p_l407_abe4c55afc_0, local_t2p_l408_0278637f05_1):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d, unit_3d0c4d3b503e, unit_73e301235121, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d = True
    with state._heap.frame(state, (local_t2p_l407_abe4c55afc_0, local_t2p_l408_0278637f05_1,)) as _roots:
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
                local_t2p_l409_9f61996219_5 = value_5
                _roots.scopes[-1].append(local_t2p_l409_9f61996219_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l409_9f61996219_5
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = _Vector([], 0)
                        local_t2p_l410_988862de5b_9 = _roots.bind(_Cell(value_9))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = _roots.keep(local_t2p_l410_988862de5b_9)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_13 = local_t2p_l408_0278637f05_1.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell("map")
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l411_d1da75cbbd_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l411_d1da75cbbd_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l411_d1da75cbbd_16
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = "values"
                                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_19, value_22)
                                _stmt_stack[-1].append(value_23)
                                local_t2p_l412_d6f2a82f83_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l412_d6f2a82f83_23)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l411_d1da75cbbd_16
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l412_d6f2a82f83_23
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_26, value_28)
                                _stmt_stack[-1].append(value_29)
                                local_t2p_l413_db0194291d_29 = value_29
                                _roots.scopes[-1].append(local_t2p_l413_db0194291d_29)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_31 = local_t2p_l413_db0194291d_29
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l411_d1da75cbbd_16
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l412_d6f2a82f83_23
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            with _roots.heap.scope_context:
                                try:
                                    value_37 = _Vector([], 0)
                                    local_t2p_l414_2e85eb511f_37 = _roots.bind(_Cell(value_37))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_39 = _roots.keep(local_t2p_l414_2e85eb511f_37)
                                value_40 = value_39
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_32, value_34, value_36, value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = value_42
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSpreadInto_288096____98a90c0f8f(state, value_12, value_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = _roots.keep(local_t2p_l410_988862de5b_9)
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
                        value_52 = local_t2p_l408_0278637f05_1.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("map")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_53, value_54)
                        _stmt_stack[-1].append(value_55)
                        local_t2p_l415_301f0c8f2d_55 = value_55
                        _roots.scopes[-1].append(local_t2p_l415_301f0c8f2d_55)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l415_301f0c8f2d_55
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = "clear"
                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_58, value_61)
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l416_80449e707c_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l416_80449e707c_62)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l415_301f0c8f2d_55
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l416_80449e707c_62
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_65, value_67)
                        _stmt_stack[-1].append(value_68)
                        local_t2p_l417_d86c330bbb_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l417_d86c330bbb_68)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = local_t2p_l417_d86c330bbb_68
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = local_t2p_l415_301f0c8f2d_55
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = local_t2p_l416_80449e707c_62
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    with _roots.heap.scope_context:
                        try:
                            value_76 = _Vector([], 0)
                            local_t2p_l418_86f5d81ddc_76 = _roots.bind(_Cell(value_76))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_78 = _roots.keep(local_t2p_l418_86f5d81ddc_76)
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
                        value_83 = local_t2p_l409_9f61996219_5
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84)
                        _stmt_stack[-1].append(value_85)
                        local_t2p_l419_2e543eb58d_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l419_2e543eb58d_85)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_87 = local_t2p_l419_2e543eb58d_85
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = "reverse"
                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_88, value_91)
                        _stmt_stack[-1].append(value_92)
                        local_t2p_l420_2323411c5e_92 = value_92
                        _roots.scopes[-1].append(local_t2p_l420_2323411c5e_92)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_94 = local_t2p_l419_2e543eb58d_85
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = local_t2p_l420_2323411c5e_92
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_95, value_97)
                        _stmt_stack[-1].append(value_98)
                        local_t2p_l421_8683cd7679_98 = value_98
                        _roots.scopes[-1].append(local_t2p_l421_8683cd7679_98)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_100 = local_t2p_l421_8683cd7679_98
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = local_t2p_l419_2e543eb58d_85
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = local_t2p_l420_2323411c5e_92
                    value_105 = _Cell(value_104)
                    _stmt_stack[-1].append(value_105)
                    with _roots.heap.scope_context:
                        try:
                            value_106 = _Vector([], 0)
                            local_t2p_l422_e0d8907585_106 = _roots.bind(_Cell(value_106))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_108 = _roots.keep(local_t2p_l422_e0d8907585_106)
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

def fn_vendor_cordis_src_utils_ts_t2p_call_677__46a9d79df1(state, local_t2p_l423_fc274b76e1_0, local_t2p_l424_7b20a309d4_1, local_t2p_l425_ecf64a3b95_2):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_677__46a9d79df1"
    with state._heap.frame(state, (local_t2p_l423_fc274b76e1_0, local_t2p_l424_7b20a309d4_1, local_t2p_l425_ecf64a3b95_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l423_fc274b76e1_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l424_7b20a309d4_1.get()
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
def fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712(state, local_t2p_l435_db9aa165d2_0, local_t2p_l436_f9299e6a57_1):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712, unit_3d0c4d3b503e, unit_73e301235121, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712 = True
    with state._heap.frame(state, (local_t2p_l435_db9aa165d2_0, local_t2p_l436_f9299e6a57_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_3 = _Vector([], 0)
                        local_t2p_l437_889804e607_3 = _roots.bind(_Cell(value_3))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_5 = _roots.keep(local_t2p_l437_889804e607_3)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = local_t2p_l436_f9299e6a57_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSpreadInto_288096____98a90c0f8f(state, value_6, value_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = _roots.keep(local_t2p_l437_889804e607_3)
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
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289(state, local_t2p_l510_f728cb540b_0, local_t2p_l511_fda375da5f_1, local_t2p_l512_06d1e42187_2, local_t2p_l513_e75f8ec5d5_3):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289, unit_309c3ac679f3, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_4 as unit_309c3ac679f3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289 = True
    with state._heap.frame(state, (local_t2p_l510_f728cb540b_0, local_t2p_l511_fda375da5f_1, local_t2p_l512_06d1e42187_2, local_t2p_l513_e75f8ec5d5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l511_fda375da5f_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l513_e75f8ec5d5_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l510_f728cb540b_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l513_e75f8ec5d5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l513_e75f8ec5d5_3.get()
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
def fn_vendor_cordis_src_utils_ts_t2p_fn_6438___ded91551dd(state, local_t2p_l556_15b400df29_0, local_t2p_l557_e2803761bd_1, local_t2p_l558_a50ee4c0e6_2, local_t2p_l559_2c535902bc_3, local_t2p_l560_5d6fc149fa_4, local_t2p_l561_b018810c9d_5, local_t2p_l562_5ff29ab6b7_6, local_t2p_l563_4270d02cdb_7, local_t2p_l564_efa1141083_8, local_t2p_l565_579a05e406_9):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_fn_6438___ded91551dd"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_6438___ded91551dd, unit_232313f05355, unit_2f7f16dcf2c4, unit_309c3ac679f3, unit_3d0c4d3b503e, unit_5b13a77dc822, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_ada3219970d7, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e747652a7159, unit_eb829ee37b31, unit_f0446fde00dd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_6438___ded91551dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_b as unit_2f7f16dcf2c4
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_4 as unit_309c3ac679f3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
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
    with state._heap.frame(state, (local_t2p_l556_15b400df29_0, local_t2p_l557_e2803761bd_1, local_t2p_l558_a50ee4c0e6_2, local_t2p_l559_2c535902bc_3, local_t2p_l560_5d6fc149fa_4, local_t2p_l561_b018810c9d_5, local_t2p_l562_5ff29ab6b7_6, local_t2p_l563_4270d02cdb_7, local_t2p_l564_efa1141083_8, local_t2p_l565_579a05e406_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = _Cell("shadow")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l566_9f1d9cc683_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("innerValue")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l567_87123bd059_17 = value_17
                _roots.scopes[-1].append(local_t2p_l567_87123bd059_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = _Cell("desc")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l568_4d938ee070_21 = value_21
                _roots.scopes[-1].append(local_t2p_l568_4d938ee070_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = _Cell("innerTracker")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l569_e4066fede4_25 = value_25
                _roots.scopes[-1].append(local_t2p_l569_e4066fede4_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l564_efa1141083_8.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("symbols")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("original")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_28, value_36)
                value_38 = value_37
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_40)
                if value_41:
                    try:
                        value_42 = local_t2p_l563_4270d02cdb_7.get()
                        _roots.operands[0].append(value_42)
                        return value_42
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
                value_43 = local_t2p_l564_efa1141083_8.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("symbols")
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("caller")
                _stmt_stack[-1].append(value_50)
                value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_44, value_52)
                value_54 = value_53
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_54,))
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_56)
                if value_57:
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l558_a50ee4c0e6_2.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59)
                        _stmt_stack[-1].append(value_60)
                        _roots.operands[0].append(value_60)
                        return value_60
                    except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l564_efa1141083_8.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l557_e2803761bd_1.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("property")
                _stmt_stack[-1].append(value_65)
                value_66 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_64, value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_62, value_67)
                value_69 = value_68
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_71)
                if value_72:
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l559_2c535902bc_3.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74)
                        _stmt_stack[-1].append(value_75)
                        _roots.operands[0].append(value_75)
                        return value_75
                    except (_Return, _Thrown) as _stmt_error:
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
                value_76 = local_t2p_l564_efa1141083_8.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_77)
                value_79 = value_78
                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = "symbol"
                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_81, value_84)
                value_86 = value_85
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_86,))
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_88)
                if value_89:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_90 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell(True)
                                _stmt_stack[-1].append(value_91)
                                value_92 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_90, value_91)
                                _stmt_stack[-1].append(value_92)
                                local_t2p_l570_031a6232cd_92 = value_92
                                _roots.scopes[-1].append(local_t2p_l570_031a6232cd_92)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_94 = local_t2p_l570_031a6232cd_92
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = "get"
                                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                                _stmt_stack[-1].append(value_97)
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_95, value_98)
                                _stmt_stack[-1].append(value_99)
                                local_t2p_l571_1d9b267f7c_99 = value_99
                                _roots.scopes[-1].append(local_t2p_l571_1d9b267f7c_99)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_101 = local_t2p_l570_031a6232cd_92
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = local_t2p_l571_1d9b267f7c_99
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_102, value_104)
                                _stmt_stack[-1].append(value_105)
                                local_t2p_l572_9c6a68fa26_105 = value_105
                                _roots.scopes[-1].append(local_t2p_l572_9c6a68fa26_105)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_107 = local_t2p_l572_9c6a68fa26_105
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l570_031a6232cd_92
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = local_t2p_l571_1d9b267f7c_99
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            with _roots.heap.scope_context:
                                try:
                                    value_113 = local_t2p_l563_4270d02cdb_7.get()
                                    value_114 = _Cell(value_113)
                                    value_115 = local_t2p_l564_efa1141083_8.get()
                                    value_116 = _Cell(value_115)
                                    value_117 = local_t2p_l565_579a05e406_9.get()
                                    value_118 = _Cell(value_117)
                                    value_119 = _Vector([value_114, value_116, value_118], 3)
                                    local_t2p_l573_faea95a5e7_119 = _roots.bind(_Cell(value_119))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_121 = _roots.keep(local_t2p_l573_faea95a5e7_119)
                                value_122 = value_121
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_108, value_110, value_112, value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = value_124
                        _roots.operands[0].append(value_125)
                        return value_125
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_126 = local_t2p_l557_e2803761bd_1.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell("associate")
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_127, value_128)
                        _stmt_stack[-1].append(value_129)
                        local_t2p_l574_0796ad2be3_129 = value_129
                        _roots.scopes[-1].append(local_t2p_l574_0796ad2be3_129)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_131 = local_t2p_l574_0796ad2be3_129
                    value_132 = _Cell(value_131)
                    _stmt_stack[-1].append(value_132)
                    value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_132)
                    if value_133:
                        value_135 = local_t2p_l559_2c535902bc_3.get()
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell("reflect")
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_138, value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell("props")
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_141, value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = ""
                        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = local_t2p_l557_e2803761bd_1.get()
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell("associate")
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_149, value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_147, value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = "."
                        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = local_t2p_l564_efa1141083_8.get()
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = ""
                        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_164,))
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_163, value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_159, value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_156, value_170)
                        _stmt_stack[-1].append(value_171)
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_144, value_172)
                        _stmt_stack[-1].append(value_173)
                        value_134 = value_173
                    else:
                        value_174 = local_t2p_l574_0796ad2be3_129
                        value_134 = value_174
                    value_175 = _roots.keep(value_134)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_176)
                if value_177:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_178 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_178)
                                value_179 = _Cell(True)
                                _stmt_stack[-1].append(value_179)
                                value_180 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_178, value_179)
                                _stmt_stack[-1].append(value_180)
                                local_t2p_l575_47f4bb310b_180 = value_180
                                _roots.scopes[-1].append(local_t2p_l575_47f4bb310b_180)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_182 = local_t2p_l575_47f4bb310b_180
                                value_183 = _Cell(value_182)
                                _stmt_stack[-1].append(value_183)
                                value_184 = "get"
                                value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_184,))
                                _stmt_stack[-1].append(value_185)
                                value_186 = _Cell(value_185)
                                _stmt_stack[-1].append(value_186)
                                value_187 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_183, value_186)
                                _stmt_stack[-1].append(value_187)
                                local_t2p_l576_40d0b7954d_187 = value_187
                                _roots.scopes[-1].append(local_t2p_l576_40d0b7954d_187)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_189 = local_t2p_l575_47f4bb310b_180
                                value_190 = _Cell(value_189)
                                _stmt_stack[-1].append(value_190)
                                value_191 = local_t2p_l576_40d0b7954d_187
                                value_192 = _Cell(value_191)
                                _stmt_stack[-1].append(value_192)
                                value_193 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_190, value_192)
                                _stmt_stack[-1].append(value_193)
                                local_t2p_l577_ad277bd12b_193 = value_193
                                _roots.scopes[-1].append(local_t2p_l577_ad277bd12b_193)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_195 = local_t2p_l577_ad277bd12b_193
                            value_196 = _Cell(value_195)
                            _stmt_stack[-1].append(value_196)
                            value_197 = local_t2p_l575_47f4bb310b_180
                            value_198 = _Cell(value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = local_t2p_l576_40d0b7954d_187
                            value_200 = _Cell(value_199)
                            _stmt_stack[-1].append(value_200)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_201 = local_t2p_l556_15b400df29_0.get()
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = _Cell(value_201)
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = ""
                                    value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_203,))
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell(value_204)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = local_t2p_l557_e2803761bd_1.get()
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = _Cell(value_206)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = _Cell("associate")
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_207, value_208)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = _Cell(value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_210)
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _Cell(value_211)
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_205, value_212)
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = _Cell(value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = "."
                                    value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = _Cell(value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = local_t2p_l564_efa1141083_8.get()
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = _Cell(value_218)
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_219)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _Cell(value_220)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = ""
                                    value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_222,))
                                    _stmt_stack[-1].append(value_223)
                                    value_224 = _Cell(value_223)
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_221, value_224)
                                    _stmt_stack[-1].append(value_225)
                                    value_226 = _Cell(value_225)
                                    _stmt_stack[-1].append(value_226)
                                    value_227 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_217, value_226)
                                    _stmt_stack[-1].append(value_227)
                                    value_228 = _Cell(value_227)
                                    _stmt_stack[-1].append(value_228)
                                    value_229 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_214, value_228)
                                    _stmt_stack[-1].append(value_229)
                                    value_230 = _Cell(value_229)
                                    _stmt_stack[-1].append(value_230)
                                    value_231 = _Cell("vendor_cordis_src_utils_ts:5118")
                                    _stmt_stack[-1].append(value_231)
                                    value_232 = _Cell("withProp")
                                    _stmt_stack[-1].append(value_232)
                                    value_233 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_233)
                                    value_234 = _Cell("")
                                    _stmt_stack[-1].append(value_234)
                                    value_235 = _Cell(True)
                                    _stmt_stack[-1].append(value_235)
                                    value_236 = _Cell(True)
                                    _stmt_stack[-1].append(value_236)
                                    def value_237():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_237()
                                        return _Function(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193, invoke, clone, state._function_code(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193), (state, ))
                                    value_238 = _roots.keep(value_237())
                                    value_239 = _Cell(value_238)
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_231, value_232, value_233, value_234, value_235, value_236, value_239)
                                    _stmt_stack[-1].append(value_240)
                                    value_241 = _Cell(value_240)
                                    _stmt_stack[-1].append(value_241)
                                    value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_242)
                                    value_243 = _Cell(value_242)
                                    _stmt_stack[-1].append(value_243)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_244 = local_t2p_l556_15b400df29_0.get()
                                            _stmt_stack[-1].append(value_244)
                                            value_245 = _Cell(value_244)
                                            _stmt_stack[-1].append(value_245)
                                            value_246 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a.get()
                                            _stmt_stack[-1].append(value_246)
                                            value_247 = _Cell(value_246)
                                            _stmt_stack[-1].append(value_247)
                                            value_248 = _Cell("symbols")
                                            _stmt_stack[-1].append(value_248)
                                            value_249 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_247, value_248)
                                            _stmt_stack[-1].append(value_249)
                                            value_250 = _Cell(value_249)
                                            _stmt_stack[-1].append(value_250)
                                            value_251 = _Cell("receiver")
                                            _stmt_stack[-1].append(value_251)
                                            value_252 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_250, value_251)
                                            _stmt_stack[-1].append(value_252)
                                            value_253 = _Cell(value_252)
                                            _stmt_stack[-1].append(value_253)
                                            value_254 = local_t2p_l565_579a05e406_9.get()
                                            _stmt_stack[-1].append(value_254)
                                            value_255 = _Cell(value_254)
                                            _stmt_stack[-1].append(value_255)
                                            value_256 = _roots.keep(_Vector([value_245, value_253, value_255], 3))
                                            local_t2p_l578_3cf192e1e4_256 = _roots.bind(_Cell(value_256))
                                        value_258 = _roots.keep(local_t2p_l578_3cf192e1e4_256)
                                        value_259 = value_258
                                    value_260 = _Cell(value_259)
                                    _stmt_stack[-1].append(value_260)
                                    value_261 = _Cell("withProp")
                                    _stmt_stack[-1].append(value_261)
                                    value_262 = _Cell(True)
                                    _stmt_stack[-1].append(value_262)
                                    value_263 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_241, value_243, value_260, value_261, value_262)
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = _Cell(value_263)
                                    _stmt_stack[-1].append(value_264)
                                    value_265 = _roots.keep(_Vector([value_202, value_230, value_264], 3))
                                    local_t2p_l579_5663c96628_265 = _roots.bind(_Cell(value_265))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_267 = _roots.keep(local_t2p_l579_5663c96628_265)
                                value_268 = value_267
                            value_269 = _Cell(value_268)
                            _stmt_stack[-1].append(value_269)
                            value_270 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_196, value_198, value_200, value_269)
                            _stmt_stack[-1].append(value_270)
                            value_271 = value_270
                        _roots.operands[0].append(value_271)
                        return value_271
                    except (_Return, _Thrown) as _stmt_error:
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
                value_272 = local_t2p_l566_9f1d9cc683_13.get()
                _stmt_stack[-1].append(value_272)
                value_273 = _Cell(value_272)
                _stmt_stack[-1].append(value_273)
                value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_274)
                value_275 = _Cell(value_274)
                _stmt_stack[-1].append(value_275)
                value_276 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_273, value_275)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_277 = local_t2p_l567_87123bd059_17
                value_278 = _Cell(value_277)
                _stmt_stack[-1].append(value_278)
                value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_279)
                value_280 = _Cell(value_279)
                _stmt_stack[-1].append(value_280)
                value_281 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_278, value_280)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_282 = local_t2p_l568_4d938ee070_21
                value_283 = _Cell(value_282)
                _stmt_stack[-1].append(value_283)
                value_284 = _Cell("vendor_cordis_src_utils_ts:3888")
                _stmt_stack[-1].append(value_284)
                value_285 = _Cell("getPropertyDescriptor")
                _stmt_stack[-1].append(value_285)
                value_286 = _Cell(2.0)
                _stmt_stack[-1].append(value_286)
                value_287 = _Cell("")
                _stmt_stack[-1].append(value_287)
                value_288 = _Cell(True)
                _stmt_stack[-1].append(value_288)
                value_289 = _Cell(True)
                _stmt_stack[-1].append(value_289)
                def value_290():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_290()
                    return _Function(unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0, invoke, clone, state._function_code(unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0), (state, ))
                value_291 = _roots.keep(value_290())
                value_292 = _Cell(value_291)
                _stmt_stack[-1].append(value_292)
                value_293 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_284, value_285, value_286, value_287, value_288, value_289, value_292)
                _stmt_stack[-1].append(value_293)
                value_294 = _Cell(value_293)
                _stmt_stack[-1].append(value_294)
                value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_295)
                value_296 = _Cell(value_295)
                _stmt_stack[-1].append(value_296)
                with _roots.heap.scope_context:
                    try:
                        value_297 = local_t2p_l563_4270d02cdb_7.get()
                        value_298 = _Cell(value_297)
                        value_299 = local_t2p_l564_efa1141083_8.get()
                        value_300 = _Cell(value_299)
                        value_301 = _Vector([value_298, value_300], 2)
                        local_t2p_l580_2e3b90f1e5_301 = _roots.bind(_Cell(value_301))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_303 = _roots.keep(local_t2p_l580_2e3b90f1e5_301)
                    value_304 = value_303
                value_305 = _Cell(value_304)
                _stmt_stack[-1].append(value_305)
                value_306 = _Cell("getPropertyDescriptor")
                _stmt_stack[-1].append(value_306)
                value_307 = _Cell(True)
                _stmt_stack[-1].append(value_307)
                value_308 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_294, value_296, value_305, value_306, value_307)
                _stmt_stack[-1].append(value_308)
                value_309 = _Cell(value_308)
                _stmt_stack[-1].append(value_309)
                value_310 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_283, value_309)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_311 = local_t2p_l568_4d938ee070_21
                        value_312 = _Cell(value_311)
                        _stmt_stack[-1].append(value_312)
                        value_313 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_312)
                        _stmt_stack[-1].append(value_313)
                        local_t2p_l581_a21ccbd132_313 = value_313
                        _roots.scopes[-1].append(local_t2p_l581_a21ccbd132_313)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_315 = local_t2p_l581_a21ccbd132_313
                    value_316 = _Cell(value_315)
                    _stmt_stack[-1].append(value_316)
                    value_317 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_316)
                    if value_317:
                        value_319 = local_t2p_l568_4d938ee070_21
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        value_321 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_320)
                        _stmt_stack[-1].append(value_321)
                        value_322 = _Cell(value_321)
                        _stmt_stack[-1].append(value_322)
                        value_323 = "value"
                        value_324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_323,))
                        _stmt_stack[-1].append(value_324)
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        value_326 = unit_73e301235121.fn_t2p_rt_core_ts_jsIn_394998____501b123f07(state, value_322, value_325)
                        value_327 = value_326
                        value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_327,))
                        _stmt_stack[-1].append(value_328)
                        value_318 = value_328
                    else:
                        value_329 = local_t2p_l581_a21ccbd132_313
                        value_318 = value_329
                    value_330 = _roots.keep(value_318)
                value_331 = _Cell(value_330)
                _stmt_stack[-1].append(value_331)
                value_332 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_331)
                if value_332:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_333 = local_t2p_l568_4d938ee070_21
                                    value_334 = _Cell(value_333)
                                    _stmt_stack[-1].append(value_334)
                                    value_335 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_334)
                                    _stmt_stack[-1].append(value_335)
                                    value_336 = _Cell(value_335)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = _Cell("value")
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_336, value_337)
                                    _stmt_stack[-1].append(value_338)
                                    local_t2p_l582_9d7e92cd4c_338 = value_338
                                    _roots.scopes[-1].append(local_t2p_l582_9d7e92cd4c_338)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_340 = local_t2p_l567_87123bd059_17
                                    value_341 = _Cell(value_340)
                                    _stmt_stack[-1].append(value_341)
                                    value_342 = local_t2p_l582_9d7e92cd4c_338
                                    value_343 = _Cell(value_342)
                                    _stmt_stack[-1].append(value_343)
                                    value_344 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_341, value_343)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_345 = local_t2p_l582_9d7e92cd4c_338
                                value_346 = value_345
                            value_347 = _roots.keep(value_346)
                    except (_Return, _Thrown) as _stmt_error:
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
                                    value_348 = _Cell("vendor_cordis_src_utils_ts:5305")
                                    _stmt_stack[-1].append(value_348)
                                    value_349 = _Cell("createShadow")
                                    _stmt_stack[-1].append(value_349)
                                    value_350 = _Cell(4.0)
                                    _stmt_stack[-1].append(value_350)
                                    value_351 = _Cell("")
                                    _stmt_stack[-1].append(value_351)
                                    value_352 = _Cell(True)
                                    _stmt_stack[-1].append(value_352)
                                    value_353 = _Cell(True)
                                    _stmt_stack[-1].append(value_353)
                                    def value_354():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_354()
                                        return _Function(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536, invoke, clone, state._function_code(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536), (state, ))
                                    value_355 = _roots.keep(value_354())
                                    value_356 = _Cell(value_355)
                                    _stmt_stack[-1].append(value_356)
                                    value_357 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_348, value_349, value_350, value_351, value_352, value_353, value_356)
                                    _stmt_stack[-1].append(value_357)
                                    value_358 = _Cell(value_357)
                                    _stmt_stack[-1].append(value_358)
                                    value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_359)
                                    value_360 = _Cell(value_359)
                                    _stmt_stack[-1].append(value_360)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_361 = local_t2p_l559_2c535902bc_3.get()
                                            _stmt_stack[-1].append(value_361)
                                            value_362 = _Cell(value_361)
                                            _stmt_stack[-1].append(value_362)
                                            value_363 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_362)
                                            _stmt_stack[-1].append(value_363)
                                            value_364 = _Cell(value_363)
                                            _stmt_stack[-1].append(value_364)
                                            value_365 = local_t2p_l563_4270d02cdb_7.get()
                                            _stmt_stack[-1].append(value_365)
                                            value_366 = _Cell(value_365)
                                            _stmt_stack[-1].append(value_366)
                                            value_367 = local_t2p_l557_e2803761bd_1.get()
                                            _stmt_stack[-1].append(value_367)
                                            value_368 = _Cell(value_367)
                                            _stmt_stack[-1].append(value_368)
                                            value_369 = _Cell("property")
                                            _stmt_stack[-1].append(value_369)
                                            value_370 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_368, value_369)
                                            _stmt_stack[-1].append(value_370)
                                            value_371 = _Cell(value_370)
                                            _stmt_stack[-1].append(value_371)
                                            value_372 = local_t2p_l565_579a05e406_9.get()
                                            _stmt_stack[-1].append(value_372)
                                            value_373 = _Cell(value_372)
                                            _stmt_stack[-1].append(value_373)
                                            value_374 = _roots.keep(_Vector([value_364, value_366, value_371, value_373], 4))
                                            local_t2p_l583_86a49d153c_374 = _roots.bind(_Cell(value_374))
                                        value_376 = _roots.keep(local_t2p_l583_86a49d153c_374)
                                        value_377 = value_376
                                    value_378 = _Cell(value_377)
                                    _stmt_stack[-1].append(value_378)
                                    value_379 = _Cell("createShadow")
                                    _stmt_stack[-1].append(value_379)
                                    value_380 = _Cell(True)
                                    _stmt_stack[-1].append(value_380)
                                    value_381 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_358, value_360, value_378, value_379, value_380)
                                    _stmt_stack[-1].append(value_381)
                                    local_t2p_l584_57f02854f9_381 = value_381
                                    _roots.scopes[-1].append(local_t2p_l584_57f02854f9_381)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_383 = local_t2p_l566_9f1d9cc683_13.get()
                                    _stmt_stack[-1].append(value_383)
                                    value_384 = _Cell(value_383)
                                    _stmt_stack[-1].append(value_384)
                                    value_385 = local_t2p_l584_57f02854f9_381
                                    value_386 = _Cell(value_385)
                                    _stmt_stack[-1].append(value_386)
                                    value_387 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_384, value_386)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_388 = local_t2p_l584_57f02854f9_381
                                value_389 = value_388
                            value_390 = _roots.keep(value_389)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_391 = _Cell("Reflect")
                                            _stmt_stack[-1].append(value_391)
                                            value_392 = _Cell(True)
                                            _stmt_stack[-1].append(value_392)
                                            value_393 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_391, value_392)
                                            _stmt_stack[-1].append(value_393)
                                            local_t2p_l585_ac66cdd81c_393 = value_393
                                            _roots.scopes[-1].append(local_t2p_l585_ac66cdd81c_393)
                                        with _roots.heap.statement_context:
                                            value_395 = local_t2p_l585_ac66cdd81c_393
                                            value_396 = _Cell(value_395)
                                            _stmt_stack[-1].append(value_396)
                                            value_397 = "get"
                                            value_398 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_397,))
                                            _stmt_stack[-1].append(value_398)
                                            value_399 = _Cell(value_398)
                                            _stmt_stack[-1].append(value_399)
                                            value_400 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_396, value_399)
                                            _stmt_stack[-1].append(value_400)
                                            local_t2p_l586_d888c7611e_400 = value_400
                                            _roots.scopes[-1].append(local_t2p_l586_d888c7611e_400)
                                        with _roots.heap.statement_context:
                                            value_402 = local_t2p_l585_ac66cdd81c_393
                                            value_403 = _Cell(value_402)
                                            _stmt_stack[-1].append(value_403)
                                            value_404 = local_t2p_l586_d888c7611e_400
                                            value_405 = _Cell(value_404)
                                            _stmt_stack[-1].append(value_405)
                                            value_406 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_403, value_405)
                                            _stmt_stack[-1].append(value_406)
                                            local_t2p_l587_ef53ba7415_406 = value_406
                                            _roots.scopes[-1].append(local_t2p_l587_ef53ba7415_406)
                                        value_408 = local_t2p_l587_ef53ba7415_406
                                        value_409 = _Cell(value_408)
                                        _stmt_stack[-1].append(value_409)
                                        value_410 = local_t2p_l585_ac66cdd81c_393
                                        value_411 = _Cell(value_410)
                                        _stmt_stack[-1].append(value_411)
                                        value_412 = local_t2p_l586_d888c7611e_400
                                        value_413 = _Cell(value_412)
                                        _stmt_stack[-1].append(value_413)
                                        def value_414():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_415 = local_t2p_l563_4270d02cdb_7.get()
                                                    _stmt_stack[-1].append(value_415)
                                                    value_416 = _Cell(value_415)
                                                    _stmt_stack[-1].append(value_416)
                                                    value_417 = local_t2p_l564_efa1141083_8.get()
                                                    _stmt_stack[-1].append(value_417)
                                                    value_418 = _Cell(value_417)
                                                    _stmt_stack[-1].append(value_418)
                                                    value_419 = local_t2p_l566_9f1d9cc683_13.get()
                                                    _stmt_stack[-1].append(value_419)
                                                    value_420 = _Cell(value_419)
                                                    _stmt_stack[-1].append(value_420)
                                                    value_421 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_420)
                                                    _stmt_stack[-1].append(value_421)
                                                    value_422 = _Cell(value_421)
                                                    _stmt_stack[-1].append(value_422)
                                                    value_423 = _roots.keep(_Vector([value_416, value_418, value_422], 3))
                                                    local_t2p_l588_bc059e6636_423 = _roots.bind(_Cell(value_423))
                                                value_425 = _roots.keep(local_t2p_l588_bc059e6636_423)
                                                value_426 = value_425
                                            return value_426
                                        value_427 = _roots.keep(value_414())
                                        value_428 = _Cell(value_427)
                                        _stmt_stack[-1].append(value_428)
                                        value_429 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_409, value_411, value_413, value_428)
                                        _stmt_stack[-1].append(value_429)
                                        value_430 = value_429
                                    local_t2p_l589_4a5b73129b_430 = value_430
                                    _roots.scopes[-1].append(local_t2p_l589_4a5b73129b_430)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_432 = local_t2p_l567_87123bd059_17
                                    value_433 = _Cell(value_432)
                                    _stmt_stack[-1].append(value_433)
                                    value_434 = local_t2p_l589_4a5b73129b_430
                                    value_435 = _Cell(value_434)
                                    _stmt_stack[-1].append(value_435)
                                    value_436 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_433, value_435)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_437 = local_t2p_l589_4a5b73129b_430
                                value_438 = value_437
                            value_439 = _roots.keep(value_438)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_440 = local_t2p_l569_e4066fede4_25
                value_441 = _Cell(value_440)
                _stmt_stack[-1].append(value_441)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_442 = local_t2p_l567_87123bd059_17
                        value_443 = _Cell(value_442)
                        _stmt_stack[-1].append(value_443)
                        value_444 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_443)
                        _stmt_stack[-1].append(value_444)
                        local_t2p_l590_c8a82b8591_444 = value_444
                        _roots.scopes[-1].append(local_t2p_l590_c8a82b8591_444)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_446 = local_t2p_l590_c8a82b8591_444
                    value_447 = value_446.tag
                    value_448 = value_447 == 0
                    value_449 = value_448
                    if not value_448:
                        value_450 = local_t2p_l590_c8a82b8591_444
                        value_451 = value_450.tag
                        value_452 = value_451 == 1
                        value_449 = value_452
                    if value_449:
                        value_454 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_454)
                        value_453 = value_454
                    else:
                        value_455 = local_t2p_l590_c8a82b8591_444
                        value_456 = _Cell(value_455)
                        _stmt_stack[-1].append(value_456)
                        value_457 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a.get()
                        _stmt_stack[-1].append(value_457)
                        value_458 = _Cell(value_457)
                        _stmt_stack[-1].append(value_458)
                        value_459 = _Cell("symbols")
                        _stmt_stack[-1].append(value_459)
                        value_460 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_458, value_459)
                        _stmt_stack[-1].append(value_460)
                        value_461 = _Cell(value_460)
                        _stmt_stack[-1].append(value_461)
                        value_462 = _Cell("tracker")
                        _stmt_stack[-1].append(value_462)
                        value_463 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_461, value_462)
                        _stmt_stack[-1].append(value_463)
                        value_464 = _Cell(value_463)
                        _stmt_stack[-1].append(value_464)
                        value_465 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_456, value_464)
                        _stmt_stack[-1].append(value_465)
                        value_453 = value_465
                    value_466 = _roots.keep(value_453)
                value_467 = _Cell(value_466)
                _stmt_stack[-1].append(value_467)
                value_468 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_441, value_467)
            except (_Return, _Thrown) as _stmt_error:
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
                value_469 = local_t2p_l569_e4066fede4_25
                value_470 = _Cell(value_469)
                _stmt_stack[-1].append(value_470)
                value_471 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_470)
                _stmt_stack[-1].append(value_471)
                value_472 = _Cell(value_471)
                _stmt_stack[-1].append(value_472)
                value_473 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_472)
                if value_473:
                    _stmt_stack.append([])
                    try:
                        value_474 = _Cell("vendor_cordis_src_utils_ts:6178")
                        _stmt_stack[-1].append(value_474)
                        value_475 = _Cell("createTraceable")
                        _stmt_stack[-1].append(value_475)
                        value_476 = _Cell(3.0)
                        _stmt_stack[-1].append(value_476)
                        value_477 = _Cell("")
                        _stmt_stack[-1].append(value_477)
                        value_478 = _Cell(True)
                        _stmt_stack[-1].append(value_478)
                        value_479 = _Cell(True)
                        _stmt_stack[-1].append(value_479)
                        def value_480():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_480()
                            return _Function(unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce, invoke, clone, state._function_code(unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce), (state, ))
                        value_481 = _roots.keep(value_480())
                        value_482 = _Cell(value_481)
                        _stmt_stack[-1].append(value_482)
                        value_483 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_474, value_475, value_476, value_477, value_478, value_479, value_482)
                        _stmt_stack[-1].append(value_483)
                        value_484 = _Cell(value_483)
                        _stmt_stack[-1].append(value_484)
                        value_485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_485)
                        value_486 = _Cell(value_485)
                        _stmt_stack[-1].append(value_486)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_487 = local_t2p_l559_2c535902bc_3.get()
                                _stmt_stack[-1].append(value_487)
                                value_488 = _Cell(value_487)
                                _stmt_stack[-1].append(value_488)
                                value_489 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_488)
                                _stmt_stack[-1].append(value_489)
                                value_490 = _Cell(value_489)
                                _stmt_stack[-1].append(value_490)
                                value_491 = local_t2p_l567_87123bd059_17
                                value_492 = _Cell(value_491)
                                _stmt_stack[-1].append(value_492)
                                value_493 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_492)
                                _stmt_stack[-1].append(value_493)
                                value_494 = _Cell(value_493)
                                _stmt_stack[-1].append(value_494)
                                value_495 = local_t2p_l569_e4066fede4_25
                                value_496 = _Cell(value_495)
                                _stmt_stack[-1].append(value_496)
                                value_497 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_496)
                                _stmt_stack[-1].append(value_497)
                                value_498 = _Cell(value_497)
                                _stmt_stack[-1].append(value_498)
                                value_499 = _roots.keep(_Vector([value_490, value_494, value_498], 3))
                                local_t2p_l591_f4ccb114d8_499 = _roots.bind(_Cell(value_499))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_501 = _roots.keep(local_t2p_l591_f4ccb114d8_499)
                            value_502 = value_501
                        value_503 = _Cell(value_502)
                        _stmt_stack[-1].append(value_503)
                        value_504 = _Cell("createTraceable")
                        _stmt_stack[-1].append(value_504)
                        value_505 = _Cell(True)
                        _stmt_stack[-1].append(value_505)
                        value_506 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_484, value_486, value_503, value_504, value_505)
                        _stmt_stack[-1].append(value_506)
                        _roots.operands[0].append(value_506)
                        return value_506
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_507 = local_t2p_l557_e2803761bd_1.get()
                                _stmt_stack[-1].append(value_507)
                                value_508 = _Cell(value_507)
                                _stmt_stack[-1].append(value_508)
                                value_509 = _Cell("noShadow")
                                _stmt_stack[-1].append(value_509)
                                value_510 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_508, value_509)
                                _stmt_stack[-1].append(value_510)
                                value_511 = _Cell(value_510)
                                _stmt_stack[-1].append(value_511)
                                value_512 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_511)
                                value_513 = not (value_512)
                                value_514 = value_513
                                value_515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_514,))
                                _stmt_stack[-1].append(value_515)
                                local_t2p_l592_8741627745_515 = value_515
                                _roots.scopes[-1].append(local_t2p_l592_8741627745_515)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_517 = local_t2p_l592_8741627745_515
                            value_518 = _Cell(value_517)
                            _stmt_stack[-1].append(value_518)
                            value_519 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_518)
                            if value_519:
                                value_521 = local_t2p_l567_87123bd059_17
                                value_522 = _Cell(value_521)
                                _stmt_stack[-1].append(value_522)
                                value_523 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_522)
                                _stmt_stack[-1].append(value_523)
                                value_524 = _Cell(value_523)
                                _stmt_stack[-1].append(value_524)
                                value_525 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_524)
                                value_526 = value_525
                                value_527 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_526,))
                                _stmt_stack[-1].append(value_527)
                                value_528 = _Cell(value_527)
                                _stmt_stack[-1].append(value_528)
                                value_529 = "function"
                                value_530 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_529,))
                                _stmt_stack[-1].append(value_530)
                                value_531 = _Cell(value_530)
                                _stmt_stack[-1].append(value_531)
                                value_532 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_528, value_531)
                                value_533 = value_532
                                value_534 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_533,))
                                _stmt_stack[-1].append(value_534)
                                value_520 = value_534
                            else:
                                value_535 = local_t2p_l592_8741627745_515
                                value_520 = value_535
                            value_536 = _roots.keep(value_520)
                        value_537 = _Cell(value_536)
                        _stmt_stack[-1].append(value_537)
                        value_538 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_537)
                        if value_538:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_539 = local_t2p_l566_9f1d9cc683_13.get()
                                            _stmt_stack[-1].append(value_539)
                                            value_540 = _Cell(value_539)
                                            _stmt_stack[-1].append(value_540)
                                            value_541 = _Cell("shadow")
                                            _stmt_stack[-1].append(value_541)
                                            value_542 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_540, value_541)
                                            _stmt_stack[-1].append(value_542)
                                            local_t2p_l593_49880a0aff_542 = value_542
                                            _roots.scopes[-1].append(local_t2p_l593_49880a0aff_542)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_544 = local_t2p_l593_49880a0aff_542
                                        value_545 = value_544.tag
                                        value_546 = value_545 == 0
                                        value_547 = value_546
                                        if not value_546:
                                            value_548 = local_t2p_l593_49880a0aff_542
                                            value_549 = value_548.tag
                                            value_550 = value_549 == 1
                                            value_547 = value_550
                                        if value_547:
                                            def value_552():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_553 = _Cell("vendor_cordis_src_utils_ts:5305")
                                                        _stmt_stack[-1].append(value_553)
                                                        value_554 = _Cell("createShadow")
                                                        _stmt_stack[-1].append(value_554)
                                                        value_555 = _Cell(4.0)
                                                        _stmt_stack[-1].append(value_555)
                                                        value_556 = _Cell("")
                                                        _stmt_stack[-1].append(value_556)
                                                        value_557 = _Cell(True)
                                                        _stmt_stack[-1].append(value_557)
                                                        value_558 = _Cell(True)
                                                        _stmt_stack[-1].append(value_558)
                                                        def value_559():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_559()
                                                            return _Function(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536, invoke, clone, state._function_code(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536), (state, ))
                                                        value_560 = _roots.keep(value_559())
                                                        value_561 = _Cell(value_560)
                                                        _stmt_stack[-1].append(value_561)
                                                        value_562 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_553, value_554, value_555, value_556, value_557, value_558, value_561)
                                                        _stmt_stack[-1].append(value_562)
                                                        value_563 = _Cell(value_562)
                                                        _stmt_stack[-1].append(value_563)
                                                        value_564 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_564)
                                                        value_565 = _Cell(value_564)
                                                        _stmt_stack[-1].append(value_565)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_566 = local_t2p_l559_2c535902bc_3.get()
                                                                _stmt_stack[-1].append(value_566)
                                                                value_567 = _Cell(value_566)
                                                                _stmt_stack[-1].append(value_567)
                                                                value_568 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_567)
                                                                _stmt_stack[-1].append(value_568)
                                                                value_569 = _Cell(value_568)
                                                                _stmt_stack[-1].append(value_569)
                                                                value_570 = local_t2p_l563_4270d02cdb_7.get()
                                                                _stmt_stack[-1].append(value_570)
                                                                value_571 = _Cell(value_570)
                                                                _stmt_stack[-1].append(value_571)
                                                                value_572 = local_t2p_l557_e2803761bd_1.get()
                                                                _stmt_stack[-1].append(value_572)
                                                                value_573 = _Cell(value_572)
                                                                _stmt_stack[-1].append(value_573)
                                                                value_574 = _Cell("property")
                                                                _stmt_stack[-1].append(value_574)
                                                                value_575 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_573, value_574)
                                                                _stmt_stack[-1].append(value_575)
                                                                value_576 = _Cell(value_575)
                                                                _stmt_stack[-1].append(value_576)
                                                                value_577 = local_t2p_l565_579a05e406_9.get()
                                                                _stmt_stack[-1].append(value_577)
                                                                value_578 = _Cell(value_577)
                                                                _stmt_stack[-1].append(value_578)
                                                                value_579 = _roots.keep(_Vector([value_569, value_571, value_576, value_578], 4))
                                                                local_t2p_l594_2eb9e74e20_579 = _roots.bind(_Cell(value_579))
                                                            value_581 = _roots.keep(local_t2p_l594_2eb9e74e20_579)
                                                            value_582 = value_581
                                                        value_583 = _Cell(value_582)
                                                        _stmt_stack[-1].append(value_583)
                                                        value_584 = _Cell("createShadow")
                                                        _stmt_stack[-1].append(value_584)
                                                        value_585 = _Cell(True)
                                                        _stmt_stack[-1].append(value_585)
                                                        value_586 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_563, value_565, value_583, value_584, value_585)
                                                        _stmt_stack[-1].append(value_586)
                                                        local_t2p_l595_702cd2a90c_586 = value_586
                                                        _roots.scopes[-1].append(local_t2p_l595_702cd2a90c_586)
                                                    with _roots.heap.statement_context:
                                                        value_588 = local_t2p_l566_9f1d9cc683_13.get()
                                                        _stmt_stack[-1].append(value_588)
                                                        value_589 = _Cell(value_588)
                                                        _stmt_stack[-1].append(value_589)
                                                        value_590 = local_t2p_l595_702cd2a90c_586
                                                        value_591 = _Cell(value_590)
                                                        _stmt_stack[-1].append(value_591)
                                                        value_592 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_589, value_591)
                                                    value_593 = local_t2p_l595_702cd2a90c_586
                                                    value_594 = value_593
                                                return value_594
                                            value_595 = _roots.keep(value_552())
                                            value_551 = value_595
                                        else:
                                            value_596 = local_t2p_l593_49880a0aff_542
                                            value_551 = value_596
                                        value_597 = _roots.keep(value_551)
                                    value_598 = _roots.keep(value_597)
                            _stmt_stack.append([])
                            try:
                                value_599 = _Cell("vendor_cordis_src_utils_ts:5693")
                                _stmt_stack[-1].append(value_599)
                                value_600 = _Cell("createShadowMethod")
                                _stmt_stack[-1].append(value_600)
                                value_601 = _Cell(4.0)
                                _stmt_stack[-1].append(value_601)
                                value_602 = _Cell("")
                                _stmt_stack[-1].append(value_602)
                                value_603 = _Cell(True)
                                _stmt_stack[-1].append(value_603)
                                value_604 = _Cell(True)
                                _stmt_stack[-1].append(value_604)
                                def value_605():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_vend_bb7b437820(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_605()
                                    return _Function(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_vend_bb7b437820, invoke, clone, state._function_code(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_vend_bb7b437820), (state, ))
                                value_606 = _roots.keep(value_605())
                                value_607 = _Cell(value_606)
                                _stmt_stack[-1].append(value_607)
                                value_608 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_599, value_600, value_601, value_602, value_603, value_604, value_607)
                                _stmt_stack[-1].append(value_608)
                                value_609 = _Cell(value_608)
                                _stmt_stack[-1].append(value_609)
                                value_610 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_610)
                                value_611 = _Cell(value_610)
                                _stmt_stack[-1].append(value_611)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_612 = local_t2p_l559_2c535902bc_3.get()
                                        _stmt_stack[-1].append(value_612)
                                        value_613 = _Cell(value_612)
                                        _stmt_stack[-1].append(value_613)
                                        value_614 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_613)
                                        _stmt_stack[-1].append(value_614)
                                        value_615 = _Cell(value_614)
                                        _stmt_stack[-1].append(value_615)
                                        value_616 = local_t2p_l567_87123bd059_17
                                        value_617 = _Cell(value_616)
                                        _stmt_stack[-1].append(value_617)
                                        value_618 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_617)
                                        _stmt_stack[-1].append(value_618)
                                        value_619 = _Cell(value_618)
                                        _stmt_stack[-1].append(value_619)
                                        value_620 = local_t2p_l565_579a05e406_9.get()
                                        _stmt_stack[-1].append(value_620)
                                        value_621 = _Cell(value_620)
                                        _stmt_stack[-1].append(value_621)
                                        value_622 = local_t2p_l566_9f1d9cc683_13.get()
                                        _stmt_stack[-1].append(value_622)
                                        value_623 = _Cell(value_622)
                                        _stmt_stack[-1].append(value_623)
                                        value_624 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_623)
                                        _stmt_stack[-1].append(value_624)
                                        value_625 = _Cell(value_624)
                                        _stmt_stack[-1].append(value_625)
                                        value_626 = _roots.keep(_Vector([value_615, value_619, value_621, value_625], 4))
                                        local_t2p_l596_a29b823e1a_626 = _roots.bind(_Cell(value_626))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_628 = _roots.keep(local_t2p_l596_a29b823e1a_626)
                                    value_629 = value_628
                                value_630 = _Cell(value_629)
                                _stmt_stack[-1].append(value_630)
                                value_631 = _Cell("createShadowMethod")
                                _stmt_stack[-1].append(value_631)
                                value_632 = _Cell(True)
                                _stmt_stack[-1].append(value_632)
                                value_633 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_609, value_611, value_630, value_631, value_632)
                                _stmt_stack[-1].append(value_633)
                                _roots.operands[0].append(value_633)
                                return value_633
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_634 = local_t2p_l567_87123bd059_17
                                value_635 = _Cell(value_634)
                                _stmt_stack[-1].append(value_635)
                                value_636 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_635)
                                _stmt_stack[-1].append(value_636)
                                _roots.operands[0].append(value_636)
                                return value_636
                            except (_Return, _Thrown) as _stmt_error:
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
                value_637 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_637)
                return value_637
            finally:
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
