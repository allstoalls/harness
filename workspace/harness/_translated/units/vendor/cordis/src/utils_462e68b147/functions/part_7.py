# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_isConstructor_e173c4b4ea = False
def fn_vendor_cordis_src_utils_ts_isConstructor_e173c4b4ea(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3):
    "Generated function: fn_vendor_cordis_src_utils_ts_isConstructor_e173c4b4ea"
    global _linked_fn_vendor_cordis_src_utils_ts_isConstructor_e173c4b4ea, unit_232313f05355, unit_51fda80c043a, unit_5b13a77dc822, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_isConstructor_e173c4b4ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_isConstructor_e173c4b4ea = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4_683efe3e44_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("prototype")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_9)
                value_11 = not (value_10)
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_14)
                if value_15:
                    try:
                        value_16 = False
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                        _roots.operands[0].append(value_17)
                        return value_17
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
                value_18 = local_t2p_l4_683efe3e44_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = state.global_vendor_cordis_src_utils_ts_GeneratorFunc_9f15a4c321.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("GeneratorFunction")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_19, value_24)
                value_26 = value_25
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_28)
                if value_29:
                    try:
                        value_30 = False
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
                        _roots.operands[0].append(value_31)
                        return value_31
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_32 = state.global_vendor_cordis_src_utils_ts_AsyncGenerato_56857a01f8.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell("AsyncGeneratorFunction")
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_33, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("Function")
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(True)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_36, value_40)
                        value_42 = not (value_41)
                        value_43 = value_42
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l5_b0cb50bf84_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l5_b0cb50bf84_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_46 = local_t2p_l5_b0cb50bf84_44
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                    if value_48:
                        value_50 = local_t2p_l4_683efe3e44_3.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = state.global_vendor_cordis_src_utils_ts_AsyncGenerato_56857a01f8.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("AsyncGeneratorFunction")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_53, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_51, value_56)
                        value_58 = value_57
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
                        _stmt_stack[-1].append(value_59)
                        value_49 = value_59
                    else:
                        value_60 = local_t2p_l5_b0cb50bf84_44
                        value_49 = value_60
                    value_61 = _roots.keep(value_49)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_62)
                if value_63:
                    try:
                        value_64 = False
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_64,))
                        _roots.operands[0].append(value_65)
                        return value_65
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
            try:
                value_66 = True
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_66,))
                _roots.operands[0].append(value_67)
                return value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_68)
                return value_68
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_module_de_d533be645d = False
def fn_vendor_cordis_src_utils_ts_t2p_module_de_d533be645d(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_module_de_d533be645d"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_module_de_d533be645d, unit_5eff9a3dc39c
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_module_de_d533be645d:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_cordis_src_utils_ts_t2p_module_de_d533be645d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459.get()
                value_2 = _Cell(value_1)
                value_3 = _Vector([value_2], 1)
                local_t2p_l360_0fb3d2e78f_3 = _roots.bind(_Cell(value_3))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l360_0fb3d2e78f_3
                _roots.operands[0].append(value_5)
                return value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_module_im_97d1a71ab1 = False
def fn_vendor_cordis_src_utils_ts_t2p_module_im_97d1a71ab1(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_module_im_97d1a71ab1"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_module_im_97d1a71ab1, unit_309c3ac679f3, unit_5f1acd6a945c
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_module_im_97d1a71ab1:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_4 as unit_309c3ac679f3
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cordis_src_utils_ts_t2p_module_im_97d1a71ab1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("defineProperty")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("@deepseek-ai/cosmokit")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_module_re_6add5b848e(state)
                    def clone():
                        return value_3()
                    return _Function(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_module_re_6add5b848e, invoke, clone, state._function_code(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_module_re_6add5b848e), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _roots.keep(_Vector([value_7], 1))
                local_t2p_l362_879b73cb89_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l362_879b73cb89_8
                _roots.operands[0].append(value_10)
                return value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_785__3c8d8e9ac6 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_785__3c8d8e9ac6(state, local_t2p_l444_0c7325cf67_0, local_t2p_l445_8af2c7bced_1, local_t2p_l446_a340583acc_2):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_785__3c8d8e9ac6"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_785__3c8d8e9ac6, unit_d0abf5c1cfe2
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_785__3c8d8e9ac6:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_9 as unit_d0abf5c1cfe2
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_785__3c8d8e9ac6 = True
    with state._heap.frame(state, (local_t2p_l444_0c7325cf67_0, local_t2p_l445_8af2c7bced_1, local_t2p_l446_a340583acc_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l444_0c7325cf67_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l445_8af2c7bced_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_method_78_a8db671d9e(state, value_5, value_7)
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_fn_8755___976e75c2d7 = False
def fn_vendor_cordis_src_utils_ts_t2p_fn_8755___976e75c2d7(state, local_t2p_l664_0e5f0726fa_0, local_t2p_l665_f03452befc_1, local_t2p_l666_e16dd55cc3_2, local_t2p_l667_78a377b956_3, local_t2p_l668_105b601752_4, local_t2p_l669_b5eb9cb06d_5, local_t2p_l670_82db0306ec_6, local_t2p_l671_de96e09137_7, local_t2p_l672_cebd02ed0f_8):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_fn_8755___976e75c2d7"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_8755___976e75c2d7, unit_232313f05355, unit_309c3ac679f3, unit_647b88bc90c4, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_8755___976e75c2d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_4 as unit_309c3ac679f3
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_e as unit_647b88bc90c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_8755___976e75c2d7 = True
    with state._heap.frame(state, (local_t2p_l664_0e5f0726fa_0, local_t2p_l665_f03452befc_1, local_t2p_l666_e16dd55cc3_2, local_t2p_l667_78a377b956_3, local_t2p_l668_105b601752_4, local_t2p_l669_b5eb9cb06d_5, local_t2p_l670_82db0306ec_6, local_t2p_l671_de96e09137_7, local_t2p_l672_cebd02ed0f_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("receiver")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l673_c96414d41c_12 = value_12
                _roots.scopes[-1].append(local_t2p_l673_c96414d41c_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l673_c96414d41c_12
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l664_0e5f0726fa_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("noShadow")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_20)
                if value_21:
                    value_23 = local_t2p_l666_e16dd55cc3_2.get()
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24)
                    _stmt_stack[-1].append(value_25)
                    value_22 = value_25
                else:
                    value_26 = _Cell("vendor_cordis_src_utils_ts:5305")
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell("createShadow")
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(4.0)
                    _stmt_stack[-1].append(value_28)
                    value_29 = _Cell("")
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell(True)
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(True)
                    _stmt_stack[-1].append(value_31)
                    def value_32():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_32()
                        return _Function(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536, invoke, clone, state._function_code(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536), (state, ))
                    value_33 = _roots.keep(value_32())
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_26, value_27, value_28, value_29, value_30, value_31, value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l665_f03452befc_1.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l670_82db0306ec_6.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l664_0e5f0726fa_0.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell("property")
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_46, value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = local_t2p_l666_e16dd55cc3_2.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _roots.keep(_Vector([value_42, value_44, value_49, value_53], 4))
                            local_t2p_l674_d1ce2788bf_54 = _roots.bind(_Cell(value_54))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_56 = _roots.keep(local_t2p_l674_d1ce2788bf_54)
                        value_57 = value_56
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = _Cell("createShadow")
                    _stmt_stack[-1].append(value_59)
                    value_60 = _Cell(True)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_36, value_38, value_58, value_59, value_60)
                    _stmt_stack[-1].append(value_61)
                    value_22 = value_61
                value_62 = _Cell(value_22)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = _Cell("vendor_cordis_src_utils_ts:9005")
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("applyTraceable")
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(4.0)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("")
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(True)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(True)
                _stmt_stack[-1].append(value_69)
                def value_70():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_c541408df2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_70()
                    return _Function(unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_c541408df2, invoke, clone, state._function_code(unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_c541408df2), (state, ))
                value_71 = _roots.keep(value_70())
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_64, value_65, value_66, value_67, value_68, value_69, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l673_c96414d41c_12
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l670_82db0306ec_6.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l671_de96e09137_7.get()
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l672_cebd02ed0f_8.get()
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _roots.keep(_Vector([value_80, value_82, value_84, value_86], 4))
                        local_t2p_l675_4094721b58_87 = _roots.bind(_Cell(value_87))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_89 = _roots.keep(local_t2p_l675_4094721b58_87)
                    value_90 = value_89
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell("applyTraceable")
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(True)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_74, value_76, value_91, value_92, value_93)
                _stmt_stack[-1].append(value_94)
                _roots.operands[0].append(value_94)
                return value_94
            except (_Return, _Thrown) as _stmt_error:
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
                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_95)
                return value_95
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_c835d0aceb = False
def fn_vendor_cordis_src_utils_ts_t2p_export_ve_c835d0aceb(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_export_ve_c835d0aceb"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_c835d0aceb, unit_647b88bc90c4, unit_8bbb157562b1
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_c835d0aceb:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_e as unit_647b88bc90c4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_c835d0aceb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("vendor_cordis_src_utils_ts:4610")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("withProps")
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
                        return unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289, invoke, clone, state._function_code(unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_ebbb2a9289), (state, ))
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

_linked_fn_vendor_cordis_src_utils_ts__initializati_1b9f95ca79 = False
def fn_vendor_cordis_src_utils_ts__initializati_1b9f95ca79(state) -> None:
    "Generated function: fn_vendor_cordis_src_utils_ts__initializati_1b9f95ca79"
    global _linked_fn_vendor_cordis_src_utils_ts__initializati_1b9f95ca79, unit_c3c968ffd7f3
    if not _linked_fn_vendor_cordis_src_utils_ts__initializati_1b9f95ca79:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_1 as unit_c3c968ffd7f3
        _linked_fn_vendor_cordis_src_utils_ts__initializati_1b9f95ca79 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c3c968ffd7f3.fn_vendor_cordis_src_utils_ts__initializati_f51578e048(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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
