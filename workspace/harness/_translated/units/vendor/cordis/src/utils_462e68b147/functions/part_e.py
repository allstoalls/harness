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
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d, unit_73e301235121, unit_8bbb157562b1, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_method_67_533c12c69d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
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
                                value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_14, value_15)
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
                                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_20,))
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_19, value_22)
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
                                value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_26, value_28)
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
                            value_42 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_32, value_34, value_36, value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = value_42
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_12, value_44)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_48)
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
                        value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_53, value_54)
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
                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_59,))
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_58, value_61)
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
                        value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_65, value_67)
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
                    value_81 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_71, value_73, value_75, value_80)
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
                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_89,))
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_88, value_91)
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
                        value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_95, value_97)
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
                    value_111 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_101, value_103, value_105, value_110)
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
                value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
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
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_method_84_ed1e966712:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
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
                        value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_6, value_8)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_12)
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
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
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
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289, unit_309c3ac679f3, unit_8bbb157562b1
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_4 as unit_309c3ac679f3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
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
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l513_e75f8ec5d5_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_17, value_18)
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
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_6438___ded91551dd, unit_2f7f16dcf2c4, unit_309c3ac679f3, unit_3d0c4d3b503e, unit_5b13a77dc822, unit_73e301235121, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_ada3219970d7, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e747652a7159, unit_f0446fde00dd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_6438___ded91551dd:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_b as unit_2f7f16dcf2c4
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_4 as unit_309c3ac679f3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_a as unit_ada3219970d7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_d as unit_e747652a7159
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_6 as unit_f0446fde00dd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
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
                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_28, value_36)
                value_38 = value_37
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_38,))
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_40)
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
                value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_49, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_44, value_52)
                value_54 = value_53
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_54,))
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_56)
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
                value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_64, value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_62, value_67)
                value_69 = value_68
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_69,))
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_71)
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
                value_78 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_129009____7c55b82138(state, value_77)
                value_79 = value_78
                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_79,))
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = "symbol"
                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_82,))
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_81, value_84)
                value_86 = value_85
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_86,))
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_88)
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
                                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_96,))
                                _stmt_stack[-1].append(value_97)
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_95, value_98)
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
                                value_105 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_102, value_104)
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
                            value_124 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_108, value_110, value_112, value_123)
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
                        value_129 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_127, value_128)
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
                    value_133 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_132)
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
                        value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_138, value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell("props")
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_141, value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = local_t2p_l557_e2803761bd_1.get()
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell("associate")
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_146, value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_149)
                        value_151 = "" + value_150
                        value_152 = local_t2p_l564_efa1141083_8.get()
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_153)
                        value_155 = value_154 + ""
                        value_156 = "." + value_155
                        value_157 = value_151 + value_156
                        value_158 = value_157
                        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_158,))
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_144, value_160)
                        _stmt_stack[-1].append(value_161)
                        value_134 = value_161
                    else:
                        value_162 = local_t2p_l574_0796ad2be3_129
                        value_134 = value_162
                    value_163 = _roots.keep(value_134)
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_164)
                if value_165:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_166 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_166)
                                value_167 = _Cell(True)
                                _stmt_stack[-1].append(value_167)
                                value_168 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_166, value_167)
                                _stmt_stack[-1].append(value_168)
                                local_t2p_l575_47f4bb310b_168 = value_168
                                _roots.scopes[-1].append(local_t2p_l575_47f4bb310b_168)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_170 = local_t2p_l575_47f4bb310b_168
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = "get"
                                value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_172,))
                                _stmt_stack[-1].append(value_173)
                                value_174 = _Cell(value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_171, value_174)
                                _stmt_stack[-1].append(value_175)
                                local_t2p_l576_40d0b7954d_175 = value_175
                                _roots.scopes[-1].append(local_t2p_l576_40d0b7954d_175)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_177 = local_t2p_l575_47f4bb310b_168
                                value_178 = _Cell(value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = local_t2p_l576_40d0b7954d_175
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_178, value_180)
                                _stmt_stack[-1].append(value_181)
                                local_t2p_l577_ad277bd12b_181 = value_181
                                _roots.scopes[-1].append(local_t2p_l577_ad277bd12b_181)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_183 = local_t2p_l577_ad277bd12b_181
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = local_t2p_l575_47f4bb310b_168
                            value_186 = _Cell(value_185)
                            _stmt_stack[-1].append(value_186)
                            value_187 = local_t2p_l576_40d0b7954d_175
                            value_188 = _Cell(value_187)
                            _stmt_stack[-1].append(value_188)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_189 = local_t2p_l556_15b400df29_0.get()
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = _Cell(value_189)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = local_t2p_l557_e2803761bd_1.get()
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = _Cell(value_191)
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = _Cell("associate")
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_192, value_193)
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = _Cell(value_194)
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_195)
                                    value_197 = "" + value_196
                                    value_198 = local_t2p_l564_efa1141083_8.get()
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = _Cell(value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_199)
                                    value_201 = value_200 + ""
                                    value_202 = "." + value_201
                                    value_203 = value_197 + value_202
                                    value_204 = value_203
                                    value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_204,))
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = _Cell(value_205)
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = _Cell("vendor_cordis_src_utils_ts:5118")
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = _Cell("withProp")
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = _Cell("")
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = _Cell(True)
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _Cell(True)
                                    _stmt_stack[-1].append(value_212)
                                    def value_213():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_213()
                                        return _Function(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193, invoke, clone, state._function_code(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193), (state, ))
                                    value_214 = _roots.keep(value_213())
                                    value_215 = _Cell(value_214)
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_207, value_208, value_209, value_210, value_211, value_212, value_215)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = _Cell(value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = _Cell(value_218)
                                    _stmt_stack[-1].append(value_219)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_220 = local_t2p_l556_15b400df29_0.get()
                                            _stmt_stack[-1].append(value_220)
                                            value_221 = _Cell(value_220)
                                            _stmt_stack[-1].append(value_221)
                                            value_222 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a.get()
                                            _stmt_stack[-1].append(value_222)
                                            value_223 = _Cell(value_222)
                                            _stmt_stack[-1].append(value_223)
                                            value_224 = _Cell("symbols")
                                            _stmt_stack[-1].append(value_224)
                                            value_225 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_223, value_224)
                                            _stmt_stack[-1].append(value_225)
                                            value_226 = _Cell(value_225)
                                            _stmt_stack[-1].append(value_226)
                                            value_227 = _Cell("receiver")
                                            _stmt_stack[-1].append(value_227)
                                            value_228 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_226, value_227)
                                            _stmt_stack[-1].append(value_228)
                                            value_229 = _Cell(value_228)
                                            _stmt_stack[-1].append(value_229)
                                            value_230 = local_t2p_l565_579a05e406_9.get()
                                            _stmt_stack[-1].append(value_230)
                                            value_231 = _Cell(value_230)
                                            _stmt_stack[-1].append(value_231)
                                            value_232 = _roots.keep(_Vector([value_221, value_229, value_231], 3))
                                            local_t2p_l578_3cf192e1e4_232 = _roots.bind(_Cell(value_232))
                                        value_234 = _roots.keep(local_t2p_l578_3cf192e1e4_232)
                                        value_235 = value_234
                                    value_236 = _Cell(value_235)
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = _Cell("withProp")
                                    _stmt_stack[-1].append(value_237)
                                    value_238 = _Cell(True)
                                    _stmt_stack[-1].append(value_238)
                                    value_239 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_217, value_219, value_236, value_237, value_238)
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = _Cell(value_239)
                                    _stmt_stack[-1].append(value_240)
                                    value_241 = _roots.keep(_Vector([value_190, value_206, value_240], 3))
                                    local_t2p_l579_5663c96628_241 = _roots.bind(_Cell(value_241))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_243 = _roots.keep(local_t2p_l579_5663c96628_241)
                                value_244 = value_243
                            value_245 = _Cell(value_244)
                            _stmt_stack[-1].append(value_245)
                            value_246 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_184, value_186, value_188, value_245)
                            _stmt_stack[-1].append(value_246)
                            value_247 = value_246
                        _roots.operands[0].append(value_247)
                        return value_247
                    except (_Return, _Thrown) as _stmt_error:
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
                value_248 = local_t2p_l566_9f1d9cc683_13.get()
                _stmt_stack[-1].append(value_248)
                value_249 = _Cell(value_248)
                _stmt_stack[-1].append(value_249)
                value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_250)
                value_251 = _Cell(value_250)
                _stmt_stack[-1].append(value_251)
                value_252 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_249, value_251)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_253 = local_t2p_l567_87123bd059_17
                value_254 = _Cell(value_253)
                _stmt_stack[-1].append(value_254)
                value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_255)
                value_256 = _Cell(value_255)
                _stmt_stack[-1].append(value_256)
                value_257 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_254, value_256)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_258 = local_t2p_l568_4d938ee070_21
                value_259 = _Cell(value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = _Cell("vendor_cordis_src_utils_ts:3888")
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell("getPropertyDescriptor")
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell(2.0)
                _stmt_stack[-1].append(value_262)
                value_263 = _Cell("")
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell(True)
                _stmt_stack[-1].append(value_264)
                value_265 = _Cell(True)
                _stmt_stack[-1].append(value_265)
                def value_266():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_266()
                    return _Function(unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0, invoke, clone, state._function_code(unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0), (state, ))
                value_267 = _roots.keep(value_266())
                value_268 = _Cell(value_267)
                _stmt_stack[-1].append(value_268)
                value_269 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_260, value_261, value_262, value_263, value_264, value_265, value_268)
                _stmt_stack[-1].append(value_269)
                value_270 = _Cell(value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_271)
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                with _roots.heap.scope_context:
                    try:
                        value_273 = local_t2p_l563_4270d02cdb_7.get()
                        value_274 = _Cell(value_273)
                        value_275 = local_t2p_l564_efa1141083_8.get()
                        value_276 = _Cell(value_275)
                        value_277 = _Vector([value_274, value_276], 2)
                        local_t2p_l580_2e3b90f1e5_277 = _roots.bind(_Cell(value_277))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_279 = _roots.keep(local_t2p_l580_2e3b90f1e5_277)
                    value_280 = value_279
                value_281 = _Cell(value_280)
                _stmt_stack[-1].append(value_281)
                value_282 = _Cell("getPropertyDescriptor")
                _stmt_stack[-1].append(value_282)
                value_283 = _Cell(True)
                _stmt_stack[-1].append(value_283)
                value_284 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_270, value_272, value_281, value_282, value_283)
                _stmt_stack[-1].append(value_284)
                value_285 = _Cell(value_284)
                _stmt_stack[-1].append(value_285)
                value_286 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_259, value_285)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_287 = local_t2p_l568_4d938ee070_21
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_288)
                        _stmt_stack[-1].append(value_289)
                        local_t2p_l581_a21ccbd132_289 = value_289
                        _roots.scopes[-1].append(local_t2p_l581_a21ccbd132_289)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_291 = local_t2p_l581_a21ccbd132_289
                    value_292 = _Cell(value_291)
                    _stmt_stack[-1].append(value_292)
                    value_293 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_292)
                    if value_293:
                        value_295 = local_t2p_l568_4d938ee070_21
                        value_296 = _Cell(value_295)
                        _stmt_stack[-1].append(value_296)
                        value_297 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_296)
                        _stmt_stack[-1].append(value_297)
                        value_298 = _Cell(value_297)
                        _stmt_stack[-1].append(value_298)
                        value_299 = "value"
                        value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_299,))
                        _stmt_stack[-1].append(value_300)
                        value_301 = _Cell(value_300)
                        _stmt_stack[-1].append(value_301)
                        value_302 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_380561____ac2c8b0513(state, value_298, value_301)
                        value_303 = value_302
                        value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_303,))
                        _stmt_stack[-1].append(value_304)
                        value_294 = value_304
                    else:
                        value_305 = local_t2p_l581_a21ccbd132_289
                        value_294 = value_305
                    value_306 = _roots.keep(value_294)
                value_307 = _Cell(value_306)
                _stmt_stack[-1].append(value_307)
                value_308 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_307)
                if value_308:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_309 = local_t2p_l568_4d938ee070_21
                                    value_310 = _Cell(value_309)
                                    _stmt_stack[-1].append(value_310)
                                    value_311 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_310)
                                    _stmt_stack[-1].append(value_311)
                                    value_312 = _Cell(value_311)
                                    _stmt_stack[-1].append(value_312)
                                    value_313 = _Cell("value")
                                    _stmt_stack[-1].append(value_313)
                                    value_314 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_312, value_313)
                                    _stmt_stack[-1].append(value_314)
                                    local_t2p_l582_9d7e92cd4c_314 = value_314
                                    _roots.scopes[-1].append(local_t2p_l582_9d7e92cd4c_314)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_316 = local_t2p_l567_87123bd059_17
                                    value_317 = _Cell(value_316)
                                    _stmt_stack[-1].append(value_317)
                                    value_318 = local_t2p_l582_9d7e92cd4c_314
                                    value_319 = _Cell(value_318)
                                    _stmt_stack[-1].append(value_319)
                                    value_320 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_317, value_319)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_321 = local_t2p_l582_9d7e92cd4c_314
                                value_322 = value_321
                            value_323 = _roots.keep(value_322)
                    except (_Return, _Thrown) as _stmt_error:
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
                                    value_324 = _Cell("vendor_cordis_src_utils_ts:5305")
                                    _stmt_stack[-1].append(value_324)
                                    value_325 = _Cell("createShadow")
                                    _stmt_stack[-1].append(value_325)
                                    value_326 = _Cell(4.0)
                                    _stmt_stack[-1].append(value_326)
                                    value_327 = _Cell("")
                                    _stmt_stack[-1].append(value_327)
                                    value_328 = _Cell(True)
                                    _stmt_stack[-1].append(value_328)
                                    value_329 = _Cell(True)
                                    _stmt_stack[-1].append(value_329)
                                    def value_330():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_330()
                                        return _Function(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536, invoke, clone, state._function_code(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536), (state, ))
                                    value_331 = _roots.keep(value_330())
                                    value_332 = _Cell(value_331)
                                    _stmt_stack[-1].append(value_332)
                                    value_333 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_324, value_325, value_326, value_327, value_328, value_329, value_332)
                                    _stmt_stack[-1].append(value_333)
                                    value_334 = _Cell(value_333)
                                    _stmt_stack[-1].append(value_334)
                                    value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_335)
                                    value_336 = _Cell(value_335)
                                    _stmt_stack[-1].append(value_336)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_337 = local_t2p_l559_2c535902bc_3.get()
                                            _stmt_stack[-1].append(value_337)
                                            value_338 = _Cell(value_337)
                                            _stmt_stack[-1].append(value_338)
                                            value_339 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_338)
                                            _stmt_stack[-1].append(value_339)
                                            value_340 = _Cell(value_339)
                                            _stmt_stack[-1].append(value_340)
                                            value_341 = local_t2p_l563_4270d02cdb_7.get()
                                            _stmt_stack[-1].append(value_341)
                                            value_342 = _Cell(value_341)
                                            _stmt_stack[-1].append(value_342)
                                            value_343 = local_t2p_l557_e2803761bd_1.get()
                                            _stmt_stack[-1].append(value_343)
                                            value_344 = _Cell(value_343)
                                            _stmt_stack[-1].append(value_344)
                                            value_345 = _Cell("property")
                                            _stmt_stack[-1].append(value_345)
                                            value_346 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_344, value_345)
                                            _stmt_stack[-1].append(value_346)
                                            value_347 = _Cell(value_346)
                                            _stmt_stack[-1].append(value_347)
                                            value_348 = local_t2p_l565_579a05e406_9.get()
                                            _stmt_stack[-1].append(value_348)
                                            value_349 = _Cell(value_348)
                                            _stmt_stack[-1].append(value_349)
                                            value_350 = _roots.keep(_Vector([value_340, value_342, value_347, value_349], 4))
                                            local_t2p_l583_86a49d153c_350 = _roots.bind(_Cell(value_350))
                                        value_352 = _roots.keep(local_t2p_l583_86a49d153c_350)
                                        value_353 = value_352
                                    value_354 = _Cell(value_353)
                                    _stmt_stack[-1].append(value_354)
                                    value_355 = _Cell("createShadow")
                                    _stmt_stack[-1].append(value_355)
                                    value_356 = _Cell(True)
                                    _stmt_stack[-1].append(value_356)
                                    value_357 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_334, value_336, value_354, value_355, value_356)
                                    _stmt_stack[-1].append(value_357)
                                    local_t2p_l584_57f02854f9_357 = value_357
                                    _roots.scopes[-1].append(local_t2p_l584_57f02854f9_357)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_359 = local_t2p_l566_9f1d9cc683_13.get()
                                    _stmt_stack[-1].append(value_359)
                                    value_360 = _Cell(value_359)
                                    _stmt_stack[-1].append(value_360)
                                    value_361 = local_t2p_l584_57f02854f9_357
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
                                value_364 = local_t2p_l584_57f02854f9_357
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_367 = _Cell("Reflect")
                                            _stmt_stack[-1].append(value_367)
                                            value_368 = _Cell(True)
                                            _stmt_stack[-1].append(value_368)
                                            value_369 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_367, value_368)
                                            _stmt_stack[-1].append(value_369)
                                            local_t2p_l585_ac66cdd81c_369 = value_369
                                            _roots.scopes[-1].append(local_t2p_l585_ac66cdd81c_369)
                                        with _roots.heap.statement_context:
                                            value_371 = local_t2p_l585_ac66cdd81c_369
                                            value_372 = _Cell(value_371)
                                            _stmt_stack[-1].append(value_372)
                                            value_373 = "get"
                                            value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_373,))
                                            _stmt_stack[-1].append(value_374)
                                            value_375 = _Cell(value_374)
                                            _stmt_stack[-1].append(value_375)
                                            value_376 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_372, value_375)
                                            _stmt_stack[-1].append(value_376)
                                            local_t2p_l586_d888c7611e_376 = value_376
                                            _roots.scopes[-1].append(local_t2p_l586_d888c7611e_376)
                                        with _roots.heap.statement_context:
                                            value_378 = local_t2p_l585_ac66cdd81c_369
                                            value_379 = _Cell(value_378)
                                            _stmt_stack[-1].append(value_379)
                                            value_380 = local_t2p_l586_d888c7611e_376
                                            value_381 = _Cell(value_380)
                                            _stmt_stack[-1].append(value_381)
                                            value_382 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_379, value_381)
                                            _stmt_stack[-1].append(value_382)
                                            local_t2p_l587_ef53ba7415_382 = value_382
                                            _roots.scopes[-1].append(local_t2p_l587_ef53ba7415_382)
                                        value_384 = local_t2p_l587_ef53ba7415_382
                                        value_385 = _Cell(value_384)
                                        _stmt_stack[-1].append(value_385)
                                        value_386 = local_t2p_l585_ac66cdd81c_369
                                        value_387 = _Cell(value_386)
                                        _stmt_stack[-1].append(value_387)
                                        value_388 = local_t2p_l586_d888c7611e_376
                                        value_389 = _Cell(value_388)
                                        _stmt_stack[-1].append(value_389)
                                        def value_390():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_391 = local_t2p_l563_4270d02cdb_7.get()
                                                    _stmt_stack[-1].append(value_391)
                                                    value_392 = _Cell(value_391)
                                                    _stmt_stack[-1].append(value_392)
                                                    value_393 = local_t2p_l564_efa1141083_8.get()
                                                    _stmt_stack[-1].append(value_393)
                                                    value_394 = _Cell(value_393)
                                                    _stmt_stack[-1].append(value_394)
                                                    value_395 = local_t2p_l566_9f1d9cc683_13.get()
                                                    _stmt_stack[-1].append(value_395)
                                                    value_396 = _Cell(value_395)
                                                    _stmt_stack[-1].append(value_396)
                                                    value_397 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_396)
                                                    _stmt_stack[-1].append(value_397)
                                                    value_398 = _Cell(value_397)
                                                    _stmt_stack[-1].append(value_398)
                                                    value_399 = _roots.keep(_Vector([value_392, value_394, value_398], 3))
                                                    local_t2p_l588_bc059e6636_399 = _roots.bind(_Cell(value_399))
                                                value_401 = _roots.keep(local_t2p_l588_bc059e6636_399)
                                                value_402 = value_401
                                            return value_402
                                        value_403 = _roots.keep(value_390())
                                        value_404 = _Cell(value_403)
                                        _stmt_stack[-1].append(value_404)
                                        value_405 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_385, value_387, value_389, value_404)
                                        _stmt_stack[-1].append(value_405)
                                        value_406 = value_405
                                    local_t2p_l589_4a5b73129b_406 = value_406
                                    _roots.scopes[-1].append(local_t2p_l589_4a5b73129b_406)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_408 = local_t2p_l567_87123bd059_17
                                    value_409 = _Cell(value_408)
                                    _stmt_stack[-1].append(value_409)
                                    value_410 = local_t2p_l589_4a5b73129b_406
                                    value_411 = _Cell(value_410)
                                    _stmt_stack[-1].append(value_411)
                                    value_412 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_409, value_411)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_413 = local_t2p_l589_4a5b73129b_406
                                value_414 = value_413
                            value_415 = _roots.keep(value_414)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_416 = local_t2p_l569_e4066fede4_25
                value_417 = _Cell(value_416)
                _stmt_stack[-1].append(value_417)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_418 = local_t2p_l567_87123bd059_17
                        value_419 = _Cell(value_418)
                        _stmt_stack[-1].append(value_419)
                        value_420 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_419)
                        _stmt_stack[-1].append(value_420)
                        local_t2p_l590_c8a82b8591_420 = value_420
                        _roots.scopes[-1].append(local_t2p_l590_c8a82b8591_420)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_422 = local_t2p_l590_c8a82b8591_420
                    value_423 = value_422.tag
                    value_424 = value_423 == 0
                    value_425 = value_424
                    if not value_424:
                        value_426 = local_t2p_l590_c8a82b8591_420
                        value_427 = value_426.tag
                        value_428 = value_427 == 1
                        value_425 = value_428
                    if value_425:
                        value_430 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_430)
                        value_429 = value_430
                    else:
                        value_431 = local_t2p_l590_c8a82b8591_420
                        value_432 = _Cell(value_431)
                        _stmt_stack[-1].append(value_432)
                        value_433 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a.get()
                        _stmt_stack[-1].append(value_433)
                        value_434 = _Cell(value_433)
                        _stmt_stack[-1].append(value_434)
                        value_435 = _Cell("symbols")
                        _stmt_stack[-1].append(value_435)
                        value_436 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_434, value_435)
                        _stmt_stack[-1].append(value_436)
                        value_437 = _Cell(value_436)
                        _stmt_stack[-1].append(value_437)
                        value_438 = _Cell("tracker")
                        _stmt_stack[-1].append(value_438)
                        value_439 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_437, value_438)
                        _stmt_stack[-1].append(value_439)
                        value_440 = _Cell(value_439)
                        _stmt_stack[-1].append(value_440)
                        value_441 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_432, value_440)
                        _stmt_stack[-1].append(value_441)
                        value_429 = value_441
                    value_442 = _roots.keep(value_429)
                value_443 = _Cell(value_442)
                _stmt_stack[-1].append(value_443)
                value_444 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_417, value_443)
            except (_Return, _Thrown) as _stmt_error:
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
                value_445 = local_t2p_l569_e4066fede4_25
                value_446 = _Cell(value_445)
                _stmt_stack[-1].append(value_446)
                value_447 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_446)
                _stmt_stack[-1].append(value_447)
                value_448 = _Cell(value_447)
                _stmt_stack[-1].append(value_448)
                value_449 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_448)
                if value_449:
                    _stmt_stack.append([])
                    try:
                        value_450 = _Cell("vendor_cordis_src_utils_ts:6178")
                        _stmt_stack[-1].append(value_450)
                        value_451 = _Cell("createTraceable")
                        _stmt_stack[-1].append(value_451)
                        value_452 = _Cell(3.0)
                        _stmt_stack[-1].append(value_452)
                        value_453 = _Cell("")
                        _stmt_stack[-1].append(value_453)
                        value_454 = _Cell(True)
                        _stmt_stack[-1].append(value_454)
                        value_455 = _Cell(True)
                        _stmt_stack[-1].append(value_455)
                        def value_456():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_456()
                            return _Function(unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce, invoke, clone, state._function_code(unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_t2p_call_vend_2be9d2ebce), (state, ))
                        value_457 = _roots.keep(value_456())
                        value_458 = _Cell(value_457)
                        _stmt_stack[-1].append(value_458)
                        value_459 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_450, value_451, value_452, value_453, value_454, value_455, value_458)
                        _stmt_stack[-1].append(value_459)
                        value_460 = _Cell(value_459)
                        _stmt_stack[-1].append(value_460)
                        value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_461)
                        value_462 = _Cell(value_461)
                        _stmt_stack[-1].append(value_462)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_463 = local_t2p_l559_2c535902bc_3.get()
                                _stmt_stack[-1].append(value_463)
                                value_464 = _Cell(value_463)
                                _stmt_stack[-1].append(value_464)
                                value_465 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_464)
                                _stmt_stack[-1].append(value_465)
                                value_466 = _Cell(value_465)
                                _stmt_stack[-1].append(value_466)
                                value_467 = local_t2p_l567_87123bd059_17
                                value_468 = _Cell(value_467)
                                _stmt_stack[-1].append(value_468)
                                value_469 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_468)
                                _stmt_stack[-1].append(value_469)
                                value_470 = _Cell(value_469)
                                _stmt_stack[-1].append(value_470)
                                value_471 = local_t2p_l569_e4066fede4_25
                                value_472 = _Cell(value_471)
                                _stmt_stack[-1].append(value_472)
                                value_473 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_472)
                                _stmt_stack[-1].append(value_473)
                                value_474 = _Cell(value_473)
                                _stmt_stack[-1].append(value_474)
                                value_475 = _roots.keep(_Vector([value_466, value_470, value_474], 3))
                                local_t2p_l591_f4ccb114d8_475 = _roots.bind(_Cell(value_475))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_477 = _roots.keep(local_t2p_l591_f4ccb114d8_475)
                            value_478 = value_477
                        value_479 = _Cell(value_478)
                        _stmt_stack[-1].append(value_479)
                        value_480 = _Cell("createTraceable")
                        _stmt_stack[-1].append(value_480)
                        value_481 = _Cell(True)
                        _stmt_stack[-1].append(value_481)
                        value_482 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_460, value_462, value_479, value_480, value_481)
                        _stmt_stack[-1].append(value_482)
                        _roots.operands[0].append(value_482)
                        return value_482
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_483 = local_t2p_l557_e2803761bd_1.get()
                                _stmt_stack[-1].append(value_483)
                                value_484 = _Cell(value_483)
                                _stmt_stack[-1].append(value_484)
                                value_485 = _Cell("noShadow")
                                _stmt_stack[-1].append(value_485)
                                value_486 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_484, value_485)
                                _stmt_stack[-1].append(value_486)
                                value_487 = _Cell(value_486)
                                _stmt_stack[-1].append(value_487)
                                value_488 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_487)
                                value_489 = not (value_488)
                                value_490 = value_489
                                value_491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_490,))
                                _stmt_stack[-1].append(value_491)
                                local_t2p_l592_8741627745_491 = value_491
                                _roots.scopes[-1].append(local_t2p_l592_8741627745_491)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_493 = local_t2p_l592_8741627745_491
                            value_494 = _Cell(value_493)
                            _stmt_stack[-1].append(value_494)
                            value_495 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_494)
                            if value_495:
                                value_497 = local_t2p_l567_87123bd059_17
                                value_498 = _Cell(value_497)
                                _stmt_stack[-1].append(value_498)
                                value_499 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_498)
                                _stmt_stack[-1].append(value_499)
                                value_500 = _Cell(value_499)
                                _stmt_stack[-1].append(value_500)
                                value_501 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_129009____7c55b82138(state, value_500)
                                value_502 = value_501
                                value_503 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_502,))
                                _stmt_stack[-1].append(value_503)
                                value_504 = _Cell(value_503)
                                _stmt_stack[-1].append(value_504)
                                value_505 = "function"
                                value_506 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_505,))
                                _stmt_stack[-1].append(value_506)
                                value_507 = _Cell(value_506)
                                _stmt_stack[-1].append(value_507)
                                value_508 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_504, value_507)
                                value_509 = value_508
                                value_510 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_509,))
                                _stmt_stack[-1].append(value_510)
                                value_496 = value_510
                            else:
                                value_511 = local_t2p_l592_8741627745_491
                                value_496 = value_511
                            value_512 = _roots.keep(value_496)
                        value_513 = _Cell(value_512)
                        _stmt_stack[-1].append(value_513)
                        value_514 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_513)
                        if value_514:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_515 = local_t2p_l566_9f1d9cc683_13.get()
                                            _stmt_stack[-1].append(value_515)
                                            value_516 = _Cell(value_515)
                                            _stmt_stack[-1].append(value_516)
                                            value_517 = _Cell("shadow")
                                            _stmt_stack[-1].append(value_517)
                                            value_518 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_516, value_517)
                                            _stmt_stack[-1].append(value_518)
                                            local_t2p_l593_49880a0aff_518 = value_518
                                            _roots.scopes[-1].append(local_t2p_l593_49880a0aff_518)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_520 = local_t2p_l593_49880a0aff_518
                                        value_521 = value_520.tag
                                        value_522 = value_521 == 0
                                        value_523 = value_522
                                        if not value_522:
                                            value_524 = local_t2p_l593_49880a0aff_518
                                            value_525 = value_524.tag
                                            value_526 = value_525 == 1
                                            value_523 = value_526
                                        if value_523:
                                            def value_528():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_529 = _Cell("vendor_cordis_src_utils_ts:5305")
                                                        _stmt_stack[-1].append(value_529)
                                                        value_530 = _Cell("createShadow")
                                                        _stmt_stack[-1].append(value_530)
                                                        value_531 = _Cell(4.0)
                                                        _stmt_stack[-1].append(value_531)
                                                        value_532 = _Cell("")
                                                        _stmt_stack[-1].append(value_532)
                                                        value_533 = _Cell(True)
                                                        _stmt_stack[-1].append(value_533)
                                                        value_534 = _Cell(True)
                                                        _stmt_stack[-1].append(value_534)
                                                        def value_535():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_535()
                                                            return _Function(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536, invoke, clone, state._function_code(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536), (state, ))
                                                        value_536 = _roots.keep(value_535())
                                                        value_537 = _Cell(value_536)
                                                        _stmt_stack[-1].append(value_537)
                                                        value_538 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_529, value_530, value_531, value_532, value_533, value_534, value_537)
                                                        _stmt_stack[-1].append(value_538)
                                                        value_539 = _Cell(value_538)
                                                        _stmt_stack[-1].append(value_539)
                                                        value_540 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_540)
                                                        value_541 = _Cell(value_540)
                                                        _stmt_stack[-1].append(value_541)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_542 = local_t2p_l559_2c535902bc_3.get()
                                                                _stmt_stack[-1].append(value_542)
                                                                value_543 = _Cell(value_542)
                                                                _stmt_stack[-1].append(value_543)
                                                                value_544 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_543)
                                                                _stmt_stack[-1].append(value_544)
                                                                value_545 = _Cell(value_544)
                                                                _stmt_stack[-1].append(value_545)
                                                                value_546 = local_t2p_l563_4270d02cdb_7.get()
                                                                _stmt_stack[-1].append(value_546)
                                                                value_547 = _Cell(value_546)
                                                                _stmt_stack[-1].append(value_547)
                                                                value_548 = local_t2p_l557_e2803761bd_1.get()
                                                                _stmt_stack[-1].append(value_548)
                                                                value_549 = _Cell(value_548)
                                                                _stmt_stack[-1].append(value_549)
                                                                value_550 = _Cell("property")
                                                                _stmt_stack[-1].append(value_550)
                                                                value_551 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_549, value_550)
                                                                _stmt_stack[-1].append(value_551)
                                                                value_552 = _Cell(value_551)
                                                                _stmt_stack[-1].append(value_552)
                                                                value_553 = local_t2p_l565_579a05e406_9.get()
                                                                _stmt_stack[-1].append(value_553)
                                                                value_554 = _Cell(value_553)
                                                                _stmt_stack[-1].append(value_554)
                                                                value_555 = _roots.keep(_Vector([value_545, value_547, value_552, value_554], 4))
                                                                local_t2p_l594_2eb9e74e20_555 = _roots.bind(_Cell(value_555))
                                                            value_557 = _roots.keep(local_t2p_l594_2eb9e74e20_555)
                                                            value_558 = value_557
                                                        value_559 = _Cell(value_558)
                                                        _stmt_stack[-1].append(value_559)
                                                        value_560 = _Cell("createShadow")
                                                        _stmt_stack[-1].append(value_560)
                                                        value_561 = _Cell(True)
                                                        _stmt_stack[-1].append(value_561)
                                                        value_562 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_539, value_541, value_559, value_560, value_561)
                                                        _stmt_stack[-1].append(value_562)
                                                        local_t2p_l595_702cd2a90c_562 = value_562
                                                        _roots.scopes[-1].append(local_t2p_l595_702cd2a90c_562)
                                                    with _roots.heap.statement_context:
                                                        value_564 = local_t2p_l566_9f1d9cc683_13.get()
                                                        _stmt_stack[-1].append(value_564)
                                                        value_565 = _Cell(value_564)
                                                        _stmt_stack[-1].append(value_565)
                                                        value_566 = local_t2p_l595_702cd2a90c_562
                                                        value_567 = _Cell(value_566)
                                                        _stmt_stack[-1].append(value_567)
                                                        value_568 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_565, value_567)
                                                    value_569 = local_t2p_l595_702cd2a90c_562
                                                    value_570 = value_569
                                                return value_570
                                            value_571 = _roots.keep(value_528())
                                            value_527 = value_571
                                        else:
                                            value_572 = local_t2p_l593_49880a0aff_518
                                            value_527 = value_572
                                        value_573 = _roots.keep(value_527)
                                    value_574 = _roots.keep(value_573)
                            _stmt_stack.append([])
                            try:
                                value_575 = _Cell("vendor_cordis_src_utils_ts:5693")
                                _stmt_stack[-1].append(value_575)
                                value_576 = _Cell("createShadowMethod")
                                _stmt_stack[-1].append(value_576)
                                value_577 = _Cell(4.0)
                                _stmt_stack[-1].append(value_577)
                                value_578 = _Cell("")
                                _stmt_stack[-1].append(value_578)
                                value_579 = _Cell(True)
                                _stmt_stack[-1].append(value_579)
                                value_580 = _Cell(True)
                                _stmt_stack[-1].append(value_580)
                                def value_581():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_vend_bb7b437820(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_581()
                                    return _Function(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_vend_bb7b437820, invoke, clone, state._function_code(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_vend_bb7b437820), (state, ))
                                value_582 = _roots.keep(value_581())
                                value_583 = _Cell(value_582)
                                _stmt_stack[-1].append(value_583)
                                value_584 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_575, value_576, value_577, value_578, value_579, value_580, value_583)
                                _stmt_stack[-1].append(value_584)
                                value_585 = _Cell(value_584)
                                _stmt_stack[-1].append(value_585)
                                value_586 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_586)
                                value_587 = _Cell(value_586)
                                _stmt_stack[-1].append(value_587)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_588 = local_t2p_l559_2c535902bc_3.get()
                                        _stmt_stack[-1].append(value_588)
                                        value_589 = _Cell(value_588)
                                        _stmt_stack[-1].append(value_589)
                                        value_590 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_589)
                                        _stmt_stack[-1].append(value_590)
                                        value_591 = _Cell(value_590)
                                        _stmt_stack[-1].append(value_591)
                                        value_592 = local_t2p_l567_87123bd059_17
                                        value_593 = _Cell(value_592)
                                        _stmt_stack[-1].append(value_593)
                                        value_594 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_593)
                                        _stmt_stack[-1].append(value_594)
                                        value_595 = _Cell(value_594)
                                        _stmt_stack[-1].append(value_595)
                                        value_596 = local_t2p_l565_579a05e406_9.get()
                                        _stmt_stack[-1].append(value_596)
                                        value_597 = _Cell(value_596)
                                        _stmt_stack[-1].append(value_597)
                                        value_598 = local_t2p_l566_9f1d9cc683_13.get()
                                        _stmt_stack[-1].append(value_598)
                                        value_599 = _Cell(value_598)
                                        _stmt_stack[-1].append(value_599)
                                        value_600 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_599)
                                        _stmt_stack[-1].append(value_600)
                                        value_601 = _Cell(value_600)
                                        _stmt_stack[-1].append(value_601)
                                        value_602 = _roots.keep(_Vector([value_591, value_595, value_597, value_601], 4))
                                        local_t2p_l596_a29b823e1a_602 = _roots.bind(_Cell(value_602))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_604 = _roots.keep(local_t2p_l596_a29b823e1a_602)
                                    value_605 = value_604
                                value_606 = _Cell(value_605)
                                _stmt_stack[-1].append(value_606)
                                value_607 = _Cell("createShadowMethod")
                                _stmt_stack[-1].append(value_607)
                                value_608 = _Cell(True)
                                _stmt_stack[-1].append(value_608)
                                value_609 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_585, value_587, value_606, value_607, value_608)
                                _stmt_stack[-1].append(value_609)
                                _roots.operands[0].append(value_609)
                                return value_609
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_610 = local_t2p_l567_87123bd059_17
                                value_611 = _Cell(value_610)
                                _stmt_stack[-1].append(value_611)
                                value_612 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_611)
                                _stmt_stack[-1].append(value_612)
                                _roots.operands[0].append(value_612)
                                return value_612
                            except (_Return, _Thrown) as _stmt_error:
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
                value_613 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_613)
                return value_613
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
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_9baa14d442, unit_0173f15dd311, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_9baa14d442:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_3 as unit_0173f15dd311
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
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
                value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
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
