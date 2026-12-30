# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____npm_cache_packages_40d85676dee7ae0556_86f32c01bf = False
def fn____npm_cache_packages_40d85676dee7ae0556_86f32c01bf(state, local_t2p_l69397_3680084636_0, local_t2p_l69398_665ff044a4_1, local_t2p_l69399_4099db5d39_2, local_t2p_l69400_6b332eda8a_3, local_t2p_l69401_90dce09b2b_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_86f32c01bf"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_86f32c01bf, unit_51fda80c043a, unit_cb6774967185
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_86f32c01bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_0 as unit_cb6774967185
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_86f32c01bf = True
    with state._heap.frame(state, (local_t2p_l69397_3680084636_0, local_t2p_l69398_665ff044a4_1, local_t2p_l69399_4099db5d39_2, local_t2p_l69400_6b332eda8a_3, local_t2p_l69401_90dce09b2b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l69397_3680084636_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l69401_90dce09b2b_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l69398_665ff044a4_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l69399_4099db5d39_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l69400_6b332eda8a_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l69401_90dce09b2b_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l69401_90dce09b2b_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_cb6774967185.fn____npm_cache_packages_40d85676dee7ae0556_c45f807b28(state, value_7, value_9, value_12, value_15, value_18, value_23, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_ea7541307d = False
def fn____npm_cache_packages_40d85676dee7ae0556_ea7541307d(state, local_t2p_l69727_cdfc6001d4_0, local_t2p_l69728_8580e8b2aa_1, local_t2p_l69729_662184b9aa_2, local_t2p_l69730_491f21185d_3):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_ea7541307d"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_ea7541307d, unit_51fda80c043a, unit_b2da44606f2a
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_ea7541307d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_f as unit_b2da44606f2a
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_ea7541307d = True
    with state._heap.frame(state, (local_t2p_l69727_cdfc6001d4_0, local_t2p_l69728_8580e8b2aa_1, local_t2p_l69729_662184b9aa_2, local_t2p_l69730_491f21185d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l69730_491f21185d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l69727_cdfc6001d4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l69728_8580e8b2aa_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l69729_662184b9aa_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l69730_491f21185d_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_b2da44606f2a.fn____npm_cache_packages_40d85676dee7ae0556_bb7e92e9f0(state, value_6, value_9, value_12, value_15, value_20)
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_c224f69387 = False
def fn____npm_cache_packages_40d85676dee7ae0556_c224f69387(state, local_t2p_l69775_ad8f25f2c9_0, local_t2p_l69776_606291513c_1, local_t2p_l69777_c2e7c44c6a_2, local_t2p_l69778_1ac647bbbd_3, local_t2p_l69779_f048649efc_4, local_t2p_l69780_cb623ba541_5, local_t2p_l69781_72cf58c953_6, local_t2p_l69782_a18a1428bc_7):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_c224f69387"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_c224f69387, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_c224f69387:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_c224f69387 = True
    with state._heap.frame(state, (local_t2p_l69775_ad8f25f2c9_0, local_t2p_l69776_606291513c_1, local_t2p_l69777_c2e7c44c6a_2, local_t2p_l69778_1ac647bbbd_3, local_t2p_l69779_f048649efc_4, local_t2p_l69780_cb623ba541_5, local_t2p_l69781_72cf58c953_6, local_t2p_l69782_a18a1428bc_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("type")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l69783_ddad52682a_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l69783_ddad52682a_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("transition")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l69784_77b998c26d_20 = value_20
                _roots.scopes[-1].append(local_t2p_l69784_77b998c26d_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l69784_77b998c26d_20
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = _Cell("transitionTypes")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l69785_f0d26bd9ee_29 = value_29
                _roots.scopes[-1].append(local_t2p_l69785_f0d26bd9ee_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l69785_f0d26bd9ee_29
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l69783_ddad52682a_11.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l69782_a18a1428bc_7.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _storage._copy_722c8d56560652(value_38, False)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_37, value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l69784_77b998c26d_20
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l69775_ad8f25f2c9_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("ReactSharedInternals")
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("T")
                _stmt_stack[-1].append(value_49)
                value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_43, value_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l69784_77b998c26d_20
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("transition")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_54, value_59)
                value_61 = not (value_60)
                value_62 = value_61
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_64)
                if value_65:
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l69785_f0d26bd9ee_29
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = local_t2p_l69784_77b998c26d_20
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell("transition")
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_69, value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell("types")
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_72, value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_67, value_75)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l69785_f0d26bd9ee_29
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell("transitionTypes")
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_80, value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_78, value_83)
                        value_85 = value_84
                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_85,))
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_87)
                        if value_88:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_90 = local_t2p_l69784_77b998c26d_20
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell("transition")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_91, value_92)
                                    _stmt_stack[-1].append(value_93)
                                    local_t2p_l69786_70f46aa4ed_93 = value_93
                                    _roots.scopes[-1].append(local_t2p_l69786_70f46aa4ed_93)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_95 = "types"
                                    value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                                    local_t2p_l69787_58a81d3d62_96 = value_96
                                    _roots.scopes[-1].append(local_t2p_l69787_58a81d3d62_96)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        def value_98():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_99 = local_t2p_l69783_ddad52682a_11.get()
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = _Cell(value_99)
                                                    _stmt_stack[-1].append(value_100)
                                                    value_101 = _Cell("type")
                                                    _stmt_stack[-1].append(value_101)
                                                    value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_100, value_101)
                                                    _stmt_stack[-1].append(value_102)
                                                    value_103 = _Cell(value_102)
                                                    _stmt_stack[-1].append(value_103)
                                                    value_104 = _roots.keep(_Vector([value_103], 1))
                                                    local_t2p_l69788_6eeb471bd4_104 = _roots.bind(_Cell(value_104))
                                                value_106 = _roots.keep(local_t2p_l69788_6eeb471bd4_104)
                                                value_107 = value_106
                                            return value_107
                                        value_108 = _roots.keep(value_98())
                                        value_109 = _Cell(value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_109)
                                        _stmt_stack[-1].append(value_110)
                                        local_t2p_l69789_a48c420098_110 = value_110
                                        _roots.scopes[-1].append(local_t2p_l69789_a48c420098_110)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_112 = local_t2p_l69786_70f46aa4ed_93
                                        value_113 = _storage._copy_722c8d56560652(value_112, False)
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = _Cell(value_113)
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = local_t2p_l69787_58a81d3d62_96
                                        value_116 = _storage._copy_722c8d56560652(value_115, False)
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = _Cell(value_116)
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = local_t2p_l69789_a48c420098_110
                                        value_119 = _storage._copy_722c8d56560652(value_118, False)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = _Cell(value_119)
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = _Cell(True)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_114, value_117, value_120, value_121)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_123 = local_t2p_l69789_a48c420098_110
                                    value_124 = _storage._copy_722c8d56560652(value_123, False)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = value_124
                                value_126 = _roots.keep(value_125)
                            value_89 = value_126
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_127 = 1.0
                                    value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_127,))
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_132 = local_t2p_l69785_f0d26bd9ee_29
                                            value_133 = _Cell(value_132)
                                            _stmt_stack[-1].append(value_133)
                                            value_134 = _Cell("transitionTypes")
                                            _stmt_stack[-1].append(value_134)
                                            value_135 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_133, value_134)
                                            _stmt_stack[-1].append(value_135)
                                            local_t2p_l69790_3ae8539644_135 = value_135
                                            _roots.scopes[-1].append(local_t2p_l69790_3ae8539644_135)
                                        with _roots.heap.statement_context:
                                            value_137 = local_t2p_l69790_3ae8539644_135
                                            value_138 = _storage._copy_722c8d56560652(value_137, False)
                                            _stmt_stack[-1].append(value_138)
                                            value_139 = _Cell(value_138)
                                            _stmt_stack[-1].append(value_139)
                                            value_140 = "indexOf"
                                            value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
                                            _stmt_stack[-1].append(value_141)
                                            value_142 = _Cell(value_141)
                                            _stmt_stack[-1].append(value_142)
                                            value_143 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_139, value_142)
                                            _stmt_stack[-1].append(value_143)
                                            local_t2p_l69791_c9212ddd89_143 = value_143
                                            _roots.scopes[-1].append(local_t2p_l69791_c9212ddd89_143)
                                        with _roots.heap.statement_context:
                                            value_145 = local_t2p_l69790_3ae8539644_135
                                            value_146 = _storage._copy_722c8d56560652(value_145, False)
                                            _stmt_stack[-1].append(value_146)
                                            value_147 = _Cell(value_146)
                                            _stmt_stack[-1].append(value_147)
                                            value_148 = local_t2p_l69791_c9212ddd89_143
                                            value_149 = _storage._copy_722c8d56560652(value_148, False)
                                            _stmt_stack[-1].append(value_149)
                                            value_150 = _Cell(value_149)
                                            _stmt_stack[-1].append(value_150)
                                            value_151 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_147, value_150)
                                            _stmt_stack[-1].append(value_151)
                                            local_t2p_l69792_5d0f7bd006_151 = value_151
                                            _roots.scopes[-1].append(local_t2p_l69792_5d0f7bd006_151)
                                        value_153 = local_t2p_l69792_5d0f7bd006_151
                                        value_154 = _storage._copy_722c8d56560652(value_153, False)
                                        _stmt_stack[-1].append(value_154)
                                        value_155 = _Cell(value_154)
                                        _stmt_stack[-1].append(value_155)
                                        value_156 = local_t2p_l69790_3ae8539644_135
                                        value_157 = _storage._copy_722c8d56560652(value_156, False)
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = _Cell(value_157)
                                        _stmt_stack[-1].append(value_158)
                                        value_159 = local_t2p_l69791_c9212ddd89_143
                                        value_160 = _storage._copy_722c8d56560652(value_159, False)
                                        _stmt_stack[-1].append(value_160)
                                        value_161 = _Cell(value_160)
                                        _stmt_stack[-1].append(value_161)
                                        def value_162():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_163 = local_t2p_l69783_ddad52682a_11.get()
                                                    _stmt_stack[-1].append(value_163)
                                                    value_164 = _Cell(value_163)
                                                    _stmt_stack[-1].append(value_164)
                                                    value_165 = _Cell("type")
                                                    _stmt_stack[-1].append(value_165)
                                                    value_166 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_164, value_165)
                                                    _stmt_stack[-1].append(value_166)
                                                    value_167 = _Cell(value_166)
                                                    _stmt_stack[-1].append(value_167)
                                                    value_168 = _roots.keep(_Vector([value_167], 1))
                                                    local_t2p_l69793_6158787a8b_168 = _roots.bind(_Cell(value_168))
                                                value_170 = _roots.keep(local_t2p_l69793_6158787a8b_168)
                                                value_171 = value_170
                                            return value_171
                                        value_172 = _roots.keep(value_162())
                                        value_173 = _Cell(value_172)
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_155, value_158, value_161, value_173)
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = value_174
                                    value_176 = _Cell(value_175)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_131, value_176)
                                    value_178 = value_177
                                    value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_178,))
                                    _stmt_stack[-1].append(value_179)
                                    local_t2p_l69794_70ff108e43_179 = value_179
                                    _roots.scopes[-1].append(local_t2p_l69794_70ff108e43_179)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_181 = local_t2p_l69794_70ff108e43_179
                                value_182 = _storage._copy_722c8d56560652(value_181, False)
                                _stmt_stack[-1].append(value_182)
                                value_183 = _Cell(value_182)
                                _stmt_stack[-1].append(value_183)
                                value_184 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_183)
                                if value_184:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_186 = local_t2p_l69785_f0d26bd9ee_29
                                            value_187 = _Cell(value_186)
                                            _stmt_stack[-1].append(value_187)
                                            value_188 = _Cell("transitionTypes")
                                            _stmt_stack[-1].append(value_188)
                                            value_189 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_187, value_188)
                                            _stmt_stack[-1].append(value_189)
                                            local_t2p_l69795_af68abd82d_189 = value_189
                                            _roots.scopes[-1].append(local_t2p_l69795_af68abd82d_189)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_191 = local_t2p_l69795_af68abd82d_189
                                            value_192 = _storage._copy_722c8d56560652(value_191, False)
                                            _stmt_stack[-1].append(value_192)
                                            value_193 = _Cell(value_192)
                                            _stmt_stack[-1].append(value_193)
                                            value_194 = "push"
                                            value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_194,))
                                            _stmt_stack[-1].append(value_195)
                                            value_196 = _Cell(value_195)
                                            _stmt_stack[-1].append(value_196)
                                            value_197 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_193, value_196)
                                            _stmt_stack[-1].append(value_197)
                                            local_t2p_l69796_e66742cbff_197 = value_197
                                            _roots.scopes[-1].append(local_t2p_l69796_e66742cbff_197)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_199 = local_t2p_l69795_af68abd82d_189
                                            value_200 = _storage._copy_722c8d56560652(value_199, False)
                                            _stmt_stack[-1].append(value_200)
                                            value_201 = _Cell(value_200)
                                            _stmt_stack[-1].append(value_201)
                                            value_202 = local_t2p_l69796_e66742cbff_197
                                            value_203 = _storage._copy_722c8d56560652(value_202, False)
                                            _stmt_stack[-1].append(value_203)
                                            value_204 = _Cell(value_203)
                                            _stmt_stack[-1].append(value_204)
                                            value_205 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_201, value_204)
                                            _stmt_stack[-1].append(value_205)
                                            local_t2p_l69797_c589cb747a_205 = value_205
                                            _roots.scopes[-1].append(local_t2p_l69797_c589cb747a_205)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_207 = local_t2p_l69797_c589cb747a_205
                                        value_208 = _storage._copy_722c8d56560652(value_207, False)
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = _Cell(value_208)
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = local_t2p_l69795_af68abd82d_189
                                        value_211 = _storage._copy_722c8d56560652(value_210, False)
                                        _stmt_stack[-1].append(value_211)
                                        value_212 = _Cell(value_211)
                                        _stmt_stack[-1].append(value_212)
                                        value_213 = local_t2p_l69796_e66742cbff_197
                                        value_214 = _storage._copy_722c8d56560652(value_213, False)
                                        _stmt_stack[-1].append(value_214)
                                        value_215 = _Cell(value_214)
                                        _stmt_stack[-1].append(value_215)
                                        def value_216():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_217 = local_t2p_l69783_ddad52682a_11.get()
                                                    _stmt_stack[-1].append(value_217)
                                                    value_218 = _Cell(value_217)
                                                    _stmt_stack[-1].append(value_218)
                                                    value_219 = _Cell("type")
                                                    _stmt_stack[-1].append(value_219)
                                                    value_220 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_218, value_219)
                                                    _stmt_stack[-1].append(value_220)
                                                    value_221 = _Cell(value_220)
                                                    _stmt_stack[-1].append(value_221)
                                                    value_222 = _roots.keep(_Vector([value_221], 1))
                                                    local_t2p_l69798_25e690d6e9_222 = _roots.bind(_Cell(value_222))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_224 = _roots.keep(local_t2p_l69798_25e690d6e9_222)
                                                value_225 = value_224
                                            return value_225
                                        value_226 = _roots.keep(value_216())
                                        value_227 = _Cell(value_226)
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_209, value_212, value_215, value_227)
                                        _stmt_stack[-1].append(value_228)
                                        value_229 = value_228
                                    value_185 = value_229
                                else:
                                    value_230 = local_t2p_l69794_70ff108e43_179
                                    value_231 = _storage._copy_722c8d56560652(value_230, False)
                                    _stmt_stack[-1].append(value_231)
                                    value_185 = value_231
                                value_232 = _roots.keep(value_185)
                            value_89 = value_232
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_233 = local_t2p_l69776_606291513c_1.get()
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell(value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = _Cell("startTransition")
                        _stmt_stack[-1].append(value_235)
                        value_236 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_234, value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_238)
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_240 = local_t2p_l69777_c2e7c44c6a_2.get()
                                        _stmt_stack[-1].append(value_240)
                                        value_241 = _Cell(value_240)
                                        _stmt_stack[-1].append(value_241)
                                        value_242 = _Cell("addTransitionType")
                                        _stmt_stack[-1].append(value_242)
                                        value_243 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_241, value_242)
                                        _stmt_stack[-1].append(value_243)
                                        local_t2p_l69799_ee34351157_243 = value_243
                                        _roots.scopes[-1].append(local_t2p_l69799_ee34351157_243)
                                    with _roots.heap.statement_context:
                                        value_245 = local_t2p_l69799_ee34351157_243
                                        value_246 = _storage._copy_722c8d56560652(value_245, False)
                                        _stmt_stack[-1].append(value_246)
                                        value_247 = _Cell(value_246)
                                        _stmt_stack[-1].append(value_247)
                                        value_248 = "bind"
                                        value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_248,))
                                        _stmt_stack[-1].append(value_249)
                                        value_250 = _Cell(value_249)
                                        _stmt_stack[-1].append(value_250)
                                        value_251 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_247, value_250)
                                        _stmt_stack[-1].append(value_251)
                                        local_t2p_l69800_10ce7f982c_251 = value_251
                                        _roots.scopes[-1].append(local_t2p_l69800_10ce7f982c_251)
                                    with _roots.heap.statement_context:
                                        value_253 = local_t2p_l69799_ee34351157_243
                                        value_254 = _storage._copy_722c8d56560652(value_253, False)
                                        _stmt_stack[-1].append(value_254)
                                        value_255 = _Cell(value_254)
                                        _stmt_stack[-1].append(value_255)
                                        value_256 = local_t2p_l69800_10ce7f982c_251
                                        value_257 = _storage._copy_722c8d56560652(value_256, False)
                                        _stmt_stack[-1].append(value_257)
                                        value_258 = _Cell(value_257)
                                        _stmt_stack[-1].append(value_258)
                                        value_259 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_255, value_258)
                                        _stmt_stack[-1].append(value_259)
                                        local_t2p_l69801_173c659474_259 = value_259
                                        _roots.scopes[-1].append(local_t2p_l69801_173c659474_259)
                                    value_261 = local_t2p_l69801_173c659474_259
                                    value_262 = _storage._copy_722c8d56560652(value_261, False)
                                    _stmt_stack[-1].append(value_262)
                                    value_263 = _Cell(value_262)
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = local_t2p_l69799_ee34351157_243
                                    value_265 = _storage._copy_722c8d56560652(value_264, False)
                                    _stmt_stack[-1].append(value_265)
                                    value_266 = _Cell(value_265)
                                    _stmt_stack[-1].append(value_266)
                                    value_267 = local_t2p_l69800_10ce7f982c_251
                                    value_268 = _storage._copy_722c8d56560652(value_267, False)
                                    _stmt_stack[-1].append(value_268)
                                    value_269 = _Cell(value_268)
                                    _stmt_stack[-1].append(value_269)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                            _stmt_stack[-1].append(value_270)
                                            value_271 = _Cell(value_270)
                                            _stmt_stack[-1].append(value_271)
                                            value_272 = local_t2p_l69783_ddad52682a_11.get()
                                            _stmt_stack[-1].append(value_272)
                                            value_273 = _Cell(value_272)
                                            _stmt_stack[-1].append(value_273)
                                            value_274 = _Cell("type")
                                            _stmt_stack[-1].append(value_274)
                                            value_275 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_273, value_274)
                                            _stmt_stack[-1].append(value_275)
                                            value_276 = _Cell(value_275)
                                            _stmt_stack[-1].append(value_276)
                                            value_277 = _roots.keep(_Vector([value_271, value_276], 2))
                                            local_t2p_l69802_de640f1180_277 = _roots.bind(_Cell(value_277))
                                        value_279 = _roots.keep(local_t2p_l69802_de640f1180_277)
                                        value_280 = value_279
                                    value_281 = _Cell(value_280)
                                    _stmt_stack[-1].append(value_281)
                                    value_282 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_263, value_266, value_269, value_281)
                                    _stmt_stack[-1].append(value_282)
                                    value_283 = value_282
                                value_284 = _Cell(value_283)
                                _stmt_stack[-1].append(value_284)
                                value_285 = _roots.keep(_Vector([value_284], 1))
                                local_t2p_l69803_ab18e622af_285 = _roots.bind(_Cell(value_285))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_287 = _roots.keep(local_t2p_l69803_ab18e622af_285)
                            value_288 = value_287
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = _Cell("startTransition")
                        _stmt_stack[-1].append(value_290)
                        value_291 = _Cell(True)
                        _stmt_stack[-1].append(value_291)
                        value_292 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_237, value_239, value_289, value_290, value_291)
                        _stmt_stack[-1].append(value_292)
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_293)
                return value_293
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_ddf3396486 = False
def fn____npm_cache_packages_40d85676dee7ae0556_ddf3396486(state, local_t2p_l69815_3920d53691_0, local_t2p_l69816_7fe9835452_1, local_t2p_l69817_eb0a25fc28_2, local_t2p_l69818_acf7be76b2_3):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_ddf3396486"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_ddf3396486, unit_4f305b13f833
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_ddf3396486:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_a as unit_4f305b13f833
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_ddf3396486 = True
    with state._heap.frame(state, (local_t2p_l69815_3920d53691_0, local_t2p_l69816_7fe9835452_1, local_t2p_l69817_eb0a25fc28_2, local_t2p_l69818_acf7be76b2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l69818_acf7be76b2_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l69815_3920d53691_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l69816_7fe9835452_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l69817_eb0a25fc28_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_4f305b13f833.fn____npm_cache_packages_40d85676dee7ae0556_23dcf0505e(state, value_6, value_9, value_12, value_15)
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_4821942b0b = False
def fn____npm_cache_packages_40d85676dee7ae0556_4821942b0b(state, local_t2p_l69857_77b0dc364f_0, local_t2p_l69858_fccae2d8e4_1, local_t2p_l69859_71ebef2414_2, local_t2p_l69860_387fcbf5a3_3):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_4821942b0b"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_4821942b0b, unit_17b7e9211340, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_4821942b0b:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_7 as unit_17b7e9211340
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_4821942b0b = True
    with state._heap.frame(state, (local_t2p_l69857_77b0dc364f_0, local_t2p_l69858_fccae2d8e4_1, local_t2p_l69859_71ebef2414_2, local_t2p_l69860_387fcbf5a3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l69860_387fcbf5a3_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l69857_77b0dc364f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l69858_fccae2d8e4_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l69859_71ebef2414_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l69860_387fcbf5a3_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l69860_387fcbf5a3_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_17b7e9211340.fn____npm_cache_packages_40d85676dee7ae0556_5317827067(state, value_6, value_9, value_12, value_15, value_20, value_25)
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_03a1b20e41 = False
def fn____npm_cache_packages_40d85676dee7ae0556_03a1b20e41(state, local_t2p_l69861_e3766d0ef9_0, local_t2p_l69862_601a895820_1, local_t2p_l69863_d2d05294be_2, local_t2p_l69864_b7c4007e12_3, local_t2p_l69865_54b6547e24_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_03a1b20e41"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_03a1b20e41, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_03a1b20e41:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_03a1b20e41 = True
    with state._heap.frame(state, (local_t2p_l69861_e3766d0ef9_0, local_t2p_l69862_601a895820_1, local_t2p_l69863_d2d05294be_2, local_t2p_l69864_b7c4007e12_3, local_t2p_l69865_54b6547e24_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("callback")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l69866_c264a0553f_8 = value_8
                _roots.scopes[-1].append(local_t2p_l69866_c264a0553f_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l69866_c264a0553f_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l69866_c264a0553f_8
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l69865_54b6547e24_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_16, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_21 = local_t2p_l69864_b7c4007e12_3.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("updater")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l69867_da40a9585f_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l69867_da40a9585f_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l69867_da40a9585f_25
                        value_28 = _storage._copy_722c8d56560652(value_27, False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = "enqueueForceUpdate"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l69868_8e632c0f46_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l69868_8e632c0f46_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l69867_da40a9585f_25
                        value_36 = _storage._copy_722c8d56560652(value_35, False)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l69868_8e632c0f46_33
                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_37, value_40)
                        _stmt_stack[-1].append(value_41)
                        local_t2p_l69869_b35e44caed_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l69869_b35e44caed_41)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = local_t2p_l69869_b35e44caed_41
                    value_44 = _storage._copy_722c8d56560652(value_43, False)
                    _stmt_stack[-1].append(value_44)
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = local_t2p_l69867_da40a9585f_25
                    value_47 = _storage._copy_722c8d56560652(value_46, False)
                    _stmt_stack[-1].append(value_47)
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l69868_8e632c0f46_33
                    value_50 = _storage._copy_722c8d56560652(value_49, False)
                    _stmt_stack[-1].append(value_50)
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_52 = local_t2p_l69864_b7c4007e12_3.get()
                            _stmt_stack[-1].append(value_52)
                            value_53 = _storage._copy_722c8d56560652(value_52, False)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l69866_c264a0553f_8
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell("callback")
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_56, value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = "forceUpdate"
                            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _roots.keep(_Vector([value_54, value_59, value_62], 3))
                            local_t2p_l69870_88ed54a326_63 = _roots.bind(_Cell(value_63))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_65 = _roots.keep(local_t2p_l69870_88ed54a326_63)
                        value_66 = value_65
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_45, value_48, value_51, value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = value_68
            except (_Return, _Thrown) as _stmt_error:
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
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_70)
                return value_70
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_b775f250e7 = False
def fn____npm_cache_packages_40d85676dee7ae0556_b775f250e7(state, local_t2p_l70014_6bef5a89e8_0, local_t2p_l70015_481e20a1ca_1, local_t2p_l70016_9098bfba1c_2, local_t2p_l70017_a97cba9ea6_3, local_t2p_l70018_7e14295235_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_b775f250e7"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_b775f250e7, unit_51fda80c043a, unit_fcb90359f6bd
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_b775f250e7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_2 as unit_fcb90359f6bd
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_b775f250e7 = True
    with state._heap.frame(state, (local_t2p_l70014_6bef5a89e8_0, local_t2p_l70015_481e20a1ca_1, local_t2p_l70016_9098bfba1c_2, local_t2p_l70017_a97cba9ea6_3, local_t2p_l70018_7e14295235_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l70014_6bef5a89e8_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l70018_7e14295235_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l70015_481e20a1ca_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l70016_9098bfba1c_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l70017_a97cba9ea6_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l70018_7e14295235_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fcb90359f6bd.fn____npm_cache_packages_40d85676dee7ae0556_5542f6ff42(state, value_7, value_9, value_12, value_15, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_4e72336d2a = False
def fn____npm_cache_packages_40d85676dee7ae0556_4e72336d2a(state, local_t2p_l70045_743bba85df_0, local_t2p_l70046_e8b1e5b669_1, local_t2p_l70047_93ceaaae0b_2, local_t2p_l70048_b480e9c249_3):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_4e72336d2a"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_4e72336d2a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_4e72336d2a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_4e72336d2a = True
    with state._heap.frame(state, (local_t2p_l70045_743bba85df_0, local_t2p_l70046_e8b1e5b669_1, local_t2p_l70047_93ceaaae0b_2, local_t2p_l70048_b480e9c249_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _roots.operands[0].append(value_5)
                return value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_6)
                return value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_e83da954a1 = False
def fn____npm_cache_packages_40d85676dee7ae0556_e83da954a1(state, local_t2p_l70382_f89875615f_0, local_t2p_l70383_a9e3a8057f_1, local_t2p_l70384_bbf0ee3b2a_2, local_t2p_l70385_0c094fefd7_3, local_t2p_l70386_e6f5f79120_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_e83da954a1"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_e83da954a1, unit_51fda80c043a, unit_cb6774967185
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_e83da954a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_0 as unit_cb6774967185
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_e83da954a1 = True
    with state._heap.frame(state, (local_t2p_l70382_f89875615f_0, local_t2p_l70383_a9e3a8057f_1, local_t2p_l70384_bbf0ee3b2a_2, local_t2p_l70385_0c094fefd7_3, local_t2p_l70386_e6f5f79120_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l70382_f89875615f_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l70386_e6f5f79120_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l70383_a9e3a8057f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l70384_bbf0ee3b2a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l70385_0c094fefd7_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l70386_e6f5f79120_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_cb6774967185.fn____npm_cache_packages_40d85676dee7ae0556_d58164952d(state, value_7, value_9, value_12, value_15, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_c0d4ebc88d = False
def fn____npm_cache_packages_40d85676dee7ae0556_c0d4ebc88d(state, local_t2p_l70540_838d17eac2_0, local_t2p_l70541_ef09831056_1, local_t2p_l70542_ad5aec9915_2, local_t2p_l70543_5a40e773ee_3, local_t2p_l70544_bf66c80f9a_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_c0d4ebc88d"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_c0d4ebc88d, unit_3a0f796b655e, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_c0d4ebc88d:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_1 as unit_3a0f796b655e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_c0d4ebc88d = True
    with state._heap.frame(state, (local_t2p_l70540_838d17eac2_0, local_t2p_l70541_ef09831056_1, local_t2p_l70542_ad5aec9915_2, local_t2p_l70543_5a40e773ee_3, local_t2p_l70544_bf66c80f9a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l70540_838d17eac2_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l70544_bf66c80f9a_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l70541_ef09831056_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l70542_ad5aec9915_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l70543_5a40e773ee_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l70544_bf66c80f9a_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_3a0f796b655e.fn____npm_cache_packages_40d85676dee7ae0556_3d7e883d55(state, value_7, value_9, value_12, value_15, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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
