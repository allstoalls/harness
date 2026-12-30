# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____npm_cache_packages_40d85676dee7ae0556_4964a6fd1a = False
def fn____npm_cache_packages_40d85676dee7ae0556_4964a6fd1a(state, local_t2p_l69261_2027c62a74_0, local_t2p_l69262_f7902ad3a8_1, local_t2p_l69263_b2919cfba5_2, local_t2p_l69264_e6d9c54829_3):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_4964a6fd1a"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_4964a6fd1a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_4964a6fd1a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_4964a6fd1a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l69261_2027c62a74_0, local_t2p_l69262_f7902ad3a8_1, local_t2p_l69263_b2919cfba5_2, local_t2p_l69264_e6d9c54829_3, _leaf_result))

_linked_fn____npm_cache_packages_40d85676dee7ae0556_02a5f6995e = False
def fn____npm_cache_packages_40d85676dee7ae0556_02a5f6995e(state, local_t2p_l69336_44aeb0f0de_0, local_t2p_l69337_604e3f0d85_1, local_t2p_l69338_27201ba15d_2, local_t2p_l69339_6ef9e0f7e0_3, local_t2p_l69340_9a690928f5_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_02a5f6995e"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_02a5f6995e, unit_1dc316610b36, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_02a5f6995e:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_c as unit_1dc316610b36
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_02a5f6995e = True
    with state._heap.frame(state, (local_t2p_l69336_44aeb0f0de_0, local_t2p_l69337_604e3f0d85_1, local_t2p_l69338_27201ba15d_2, local_t2p_l69339_6ef9e0f7e0_3, local_t2p_l69340_9a690928f5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l69336_44aeb0f0de_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l69340_9a690928f5_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l69337_604e3f0d85_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l69338_27201ba15d_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l69339_6ef9e0f7e0_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l69340_9a690928f5_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l69340_9a690928f5_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_e2778ff02d(state, value_7, value_9, value_12, value_15, value_18, value_23, value_28)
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_3c2758c18d = False
def fn____npm_cache_packages_40d85676dee7ae0556_3c2758c18d(state, local_t2p_l69646_7b1f94943d_0, local_t2p_l69647_0795ce0c0b_1, local_t2p_l69648_2af6b8dad8_2, local_t2p_l69649_db7da29688_3, local_t2p_l69650_bf07614a16_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_3c2758c18d"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_3c2758c18d, unit_1f9095525dce, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_3c2758c18d:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_d as unit_1f9095525dce
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_3c2758c18d = True
    with state._heap.frame(state, (local_t2p_l69646_7b1f94943d_0, local_t2p_l69647_0795ce0c0b_1, local_t2p_l69648_2af6b8dad8_2, local_t2p_l69649_db7da29688_3, local_t2p_l69650_bf07614a16_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l69646_7b1f94943d_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l69650_bf07614a16_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l69647_0795ce0c0b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l69648_2af6b8dad8_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l69649_db7da29688_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l69650_bf07614a16_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l69650_bf07614a16_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l69650_bf07614a16_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(2.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_bddb896688(state, value_7, value_9, value_12, value_15, value_18, value_23, value_28, value_33)
                _stmt_stack[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_bf7ed47b73 = False
def fn____npm_cache_packages_40d85676dee7ae0556_bf7ed47b73(state, local_t2p_l69651_c3987bf08c_0, local_t2p_l69652_22a5c8ee71_1, local_t2p_l69653_d7edce34ac_2, local_t2p_l69654_e74e46dfed_3, local_t2p_l69655_63901f0d58_4, local_t2p_l69656_a562a2b175_5, local_t2p_l69657_73beb6896e_6):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_bf7ed47b73"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_bf7ed47b73, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_bf7ed47b73:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_bf7ed47b73 = True
    with state._heap.frame(state, (local_t2p_l69651_c3987bf08c_0, local_t2p_l69652_22a5c8ee71_1, local_t2p_l69653_d7edce34ac_2, local_t2p_l69654_e74e46dfed_3, local_t2p_l69655_63901f0d58_4, local_t2p_l69656_a562a2b175_5, local_t2p_l69657_73beb6896e_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("moduleObject")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l69658_65256d01b9_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l69658_65256d01b9_10.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l69658_65256d01b9_10.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l69657_73beb6896e_6.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_18, value_21)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_23 = 0.0
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l69651_c3987bf08c_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("payload")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("_status")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_25, value_33)
                        value_35 = value_34
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l69659_e30bef8c20_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l69659_e30bef8c20_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = local_t2p_l69659_e30bef8c20_36
                    value_39 = _storage._copy_722c8d56560652(value_38, False)
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40)
                    if value_41:
                        value_43 = local_t2p_l69659_e30bef8c20_36
                        value_44 = _storage._copy_722c8d56560652(value_43, False)
                        _stmt_stack[-1].append(value_44)
                        value_42 = value_44
                    else:
                        value_45 = 1.0
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_45,))
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l69651_c3987bf08c_0.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell("payload")
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_51, value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell("_status")
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_49, value_57)
                        value_59 = value_58
                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_59,))
                        _stmt_stack[-1].append(value_60)
                        value_42 = value_60
                    value_61 = _roots.keep(value_42)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_62)
                if value_63:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_64 = local_t2p_l69651_c3987bf08c_0.get()
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = _Cell("payload")
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_65, value_66)
                                        _stmt_stack[-1].append(value_67)
                                        local_t2p_l69660_80028d5ac2_67 = value_67
                                        _roots.scopes[-1].append(local_t2p_l69660_80028d5ac2_67)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_69 = "_status"
                                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                                        local_t2p_l69661_4b9fa62efd_70 = value_70
                                        _roots.scopes[-1].append(local_t2p_l69661_4b9fa62efd_70)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        try:
                                            value_72 = 1.0
                                            value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_72,))
                                            local_t2p_l69662_9cfb5e251d_73 = value_73
                                            _roots.scopes[-1].append(local_t2p_l69662_9cfb5e251d_73)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_75 = local_t2p_l69660_80028d5ac2_67
                                            value_76 = _storage._copy_722c8d56560652(value_75, False)
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = _Cell(value_76)
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = local_t2p_l69661_4b9fa62efd_70
                                            value_79 = _storage._copy_722c8d56560652(value_78, False)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = _Cell(value_79)
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = local_t2p_l69662_9cfb5e251d_73
                                            value_82 = _storage._copy_722c8d56560652(value_81, False)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _Cell(value_82)
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = _Cell(True)
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_77, value_80, value_83, value_84)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_86 = local_t2p_l69662_9cfb5e251d_73
                                        value_87 = _storage._copy_722c8d56560652(value_86, False)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = value_87
                                    value_89 = _roots.keep(value_88)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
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
                                        value_90 = local_t2p_l69651_c3987bf08c_0.get()
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = _Cell(value_90)
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = _Cell("payload")
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_91, value_92)
                                        _stmt_stack[-1].append(value_93)
                                        local_t2p_l69663_d6b8813899_93 = value_93
                                        _roots.scopes[-1].append(local_t2p_l69663_d6b8813899_93)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_95 = "_result"
                                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                                        local_t2p_l69664_6d133accc2_96 = value_96
                                        _roots.scopes[-1].append(local_t2p_l69664_6d133accc2_96)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_98 = local_t2p_l69658_65256d01b9_10.get()
                                            _stmt_stack[-1].append(value_98)
                                            value_99 = _Cell(value_98)
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = _Cell("moduleObject")
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_99, value_100)
                                            _stmt_stack[-1].append(value_101)
                                            local_t2p_l69665_89d88d5bef_101 = value_101
                                            _roots.scopes[-1].append(local_t2p_l69665_89d88d5bef_101)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_103 = local_t2p_l69663_d6b8813899_93
                                            value_104 = _storage._copy_722c8d56560652(value_103, False)
                                            _stmt_stack[-1].append(value_104)
                                            value_105 = _Cell(value_104)
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = local_t2p_l69664_6d133accc2_96
                                            value_107 = _storage._copy_722c8d56560652(value_106, False)
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = _Cell(value_107)
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = local_t2p_l69665_89d88d5bef_101
                                            value_110 = _storage._copy_722c8d56560652(value_109, False)
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = _Cell(value_110)
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = _Cell(True)
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_105, value_108, value_111, value_112)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_114 = local_t2p_l69665_89d88d5bef_101
                                        value_115 = _storage._copy_722c8d56560652(value_114, False)
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = value_115
                                    value_117 = _roots.keep(value_116)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_118 = 0.0
                                            value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_118,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = value_120
                                    value_122 = _Cell(value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = local_t2p_l69652_22a5c8ee71_1.get()
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _Cell("thenable")
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_124, value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell("status")
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_127, value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_122, value_130)
                                    value_132 = value_131
                                    value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_132,))
                                    _stmt_stack[-1].append(value_133)
                                    local_t2p_l69666_ed027092d5_133 = value_133
                                    _roots.scopes[-1].append(local_t2p_l69666_ed027092d5_133)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_135 = local_t2p_l69666_ed027092d5_133
                                value_136 = _storage._copy_722c8d56560652(value_135, False)
                                _stmt_stack[-1].append(value_136)
                                value_137 = _Cell(value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_137)
                                if value_138:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_140():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_141 = local_t2p_l69652_22a5c8ee71_1.get()
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = _Cell(value_141)
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = _Cell("thenable")
                                                        _stmt_stack[-1].append(value_143)
                                                        value_144 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_142, value_143)
                                                        _stmt_stack[-1].append(value_144)
                                                        local_t2p_l69667_ef321614be_144 = value_144
                                                        _roots.scopes[-1].append(local_t2p_l69667_ef321614be_144)
                                                    try:
                                                        value_146 = "status"
                                                        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
                                                        local_t2p_l69668_533d8fde49_147 = value_147
                                                        _roots.scopes[-1].append(local_t2p_l69668_533d8fde49_147)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_149 = "fulfilled"
                                                            value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_149,))
                                                            local_t2p_l69669_6128ba5645_150 = value_150
                                                            _roots.scopes[-1].append(local_t2p_l69669_6128ba5645_150)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_152 = local_t2p_l69667_ef321614be_144
                                                            value_153 = _storage._copy_722c8d56560652(value_152, False)
                                                            _stmt_stack[-1].append(value_153)
                                                            value_154 = _Cell(value_153)
                                                            _stmt_stack[-1].append(value_154)
                                                            value_155 = local_t2p_l69668_533d8fde49_147
                                                            value_156 = _storage._copy_722c8d56560652(value_155, False)
                                                            _stmt_stack[-1].append(value_156)
                                                            value_157 = _Cell(value_156)
                                                            _stmt_stack[-1].append(value_157)
                                                            value_158 = local_t2p_l69669_6128ba5645_150
                                                            value_159 = _storage._copy_722c8d56560652(value_158, False)
                                                            _stmt_stack[-1].append(value_159)
                                                            value_160 = _Cell(value_159)
                                                            _stmt_stack[-1].append(value_160)
                                                            value_161 = _Cell(True)
                                                            _stmt_stack[-1].append(value_161)
                                                            value_162 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_154, value_157, value_160, value_161)
                                                        value_163 = local_t2p_l69669_6128ba5645_150
                                                        value_164 = _storage._copy_722c8d56560652(value_163, False)
                                                        _stmt_stack[-1].append(value_164)
                                                        value_165 = value_164
                                                    value_166 = _roots.keep(value_165)
                                                return value_166
                                            value_167 = _roots.keep(value_140())
                                        def value_168():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_169 = local_t2p_l69652_22a5c8ee71_1.get()
                                                    _stmt_stack[-1].append(value_169)
                                                    value_170 = _Cell(value_169)
                                                    _stmt_stack[-1].append(value_170)
                                                    value_171 = _Cell("thenable")
                                                    _stmt_stack[-1].append(value_171)
                                                    value_172 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_170, value_171)
                                                    _stmt_stack[-1].append(value_172)
                                                    local_t2p_l69670_ce5b590f7a_172 = value_172
                                                    _roots.scopes[-1].append(local_t2p_l69670_ce5b590f7a_172)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_174 = "value"
                                                    value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
                                                    local_t2p_l69671_85ce75ddfa_175 = value_175
                                                    _roots.scopes[-1].append(local_t2p_l69671_85ce75ddfa_175)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_177 = local_t2p_l69658_65256d01b9_10.get()
                                                        _stmt_stack[-1].append(value_177)
                                                        value_178 = _Cell(value_177)
                                                        _stmt_stack[-1].append(value_178)
                                                        value_179 = _Cell("moduleObject")
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_178, value_179)
                                                        _stmt_stack[-1].append(value_180)
                                                        local_t2p_l69672_ac3d6357ff_180 = value_180
                                                        _roots.scopes[-1].append(local_t2p_l69672_ac3d6357ff_180)
                                                    with _roots.heap.statement_context:
                                                        value_182 = local_t2p_l69670_ce5b590f7a_172
                                                        value_183 = _storage._copy_722c8d56560652(value_182, False)
                                                        _stmt_stack[-1].append(value_183)
                                                        value_184 = _Cell(value_183)
                                                        _stmt_stack[-1].append(value_184)
                                                        value_185 = local_t2p_l69671_85ce75ddfa_175
                                                        value_186 = _storage._copy_722c8d56560652(value_185, False)
                                                        _stmt_stack[-1].append(value_186)
                                                        value_187 = _Cell(value_186)
                                                        _stmt_stack[-1].append(value_187)
                                                        value_188 = local_t2p_l69672_ac3d6357ff_180
                                                        value_189 = _storage._copy_722c8d56560652(value_188, False)
                                                        _stmt_stack[-1].append(value_189)
                                                        value_190 = _Cell(value_189)
                                                        _stmt_stack[-1].append(value_190)
                                                        value_191 = _Cell(True)
                                                        _stmt_stack[-1].append(value_191)
                                                        value_192 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_184, value_187, value_190, value_191)
                                                    value_193 = local_t2p_l69672_ac3d6357ff_180
                                                    value_194 = _storage._copy_722c8d56560652(value_193, False)
                                                    _stmt_stack[-1].append(value_194)
                                                    value_195 = value_194
                                                value_196 = _roots.keep(value_195)
                                            return value_196
                                        value_197 = _roots.keep(value_168())
                                        value_198 = value_197
                                    value_139 = value_198
                                else:
                                    value_199 = local_t2p_l69666_ed027092d5_133
                                    value_200 = _storage._copy_722c8d56560652(value_199, False)
                                    _stmt_stack[-1].append(value_200)
                                    value_139 = value_200
                                value_201 = _roots.keep(value_139)
                            value_202 = _roots.keep(value_201)
                else:
                    pass
            try:
                value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_203)
                return value_203
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_41f00ff728 = False
def fn____npm_cache_packages_40d85676dee7ae0556_41f00ff728(state, local_t2p_l69701_94634fea6c_0, local_t2p_l69702_37b4620102_1, local_t2p_l69703_9d36d288fe_2, local_t2p_l69704_52dbc6c13c_3, local_t2p_l69705_1f049c896f_4, local_t2p_l69706_058046f62c_5):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_41f00ff728"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_41f00ff728, unit_51fda80c043a, unit_e2652c611e83
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_41f00ff728:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_9 as unit_e2652c611e83
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_41f00ff728 = True
    with state._heap.frame(state, (local_t2p_l69701_94634fea6c_0, local_t2p_l69702_37b4620102_1, local_t2p_l69703_9d36d288fe_2, local_t2p_l69704_52dbc6c13c_3, local_t2p_l69705_1f049c896f_4, local_t2p_l69706_058046f62c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l69701_94634fea6c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l69702_37b4620102_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l69706_058046f62c_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l69703_9d36d288fe_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l69704_52dbc6c13c_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l69705_1f049c896f_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l69706_058046f62c_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_e2652c611e83.fn____npm_cache_packages_40d85676dee7ae0556_17c012259a(state, value_8, value_10, value_12, value_15, value_18, value_21, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_263c46ae77 = False
def fn____npm_cache_packages_40d85676dee7ae0556_263c46ae77(state, local_t2p_l69938_0cd13ce541_0, local_t2p_l69939_e1340ced98_1, local_t2p_l69940_86954d3db5_2, local_t2p_l69941_68bfbdb792_3, local_t2p_l69942_21647a627e_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_263c46ae77"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_263c46ae77, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_263c46ae77:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_263c46ae77 = True
    with state._heap.frame(state, (local_t2p_l69938_0cd13ce541_0, local_t2p_l69939_e1340ced98_1, local_t2p_l69940_86954d3db5_2, local_t2p_l69941_68bfbdb792_3, local_t2p_l69942_21647a627e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l69938_0cd13ce541_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("n")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l69943_0722135de1_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l69943_0722135de1_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l69943_0722135de1_11
                        value_14 = _storage._copy_722c8d56560652(value_13, False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(1.0)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l69944_9f6ef1d4fd_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l69944_9f6ef1d4fd_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l69938_0cd13ce541_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l69944_9f6ef1d4fd_17
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_20, value_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l69943_0722135de1_11
                    value_26 = _storage._copy_722c8d56560652(value_25, False)
                    _stmt_stack[-1].append(value_26)
                    value_27 = value_26
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_28)
                return value_28
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_40d85676dee7ae0556_695febdd4e(state, local_t2p_l69945_2c314e640a_0, local_t2p_l69946_358b3382a7_1, local_t2p_l69947_69204eeddf_2, local_t2p_l69948_f2f8f125bc_3, local_t2p_l69949_2c7ad4cece_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_695febdd4e"
    with state._heap.frame(state, (local_t2p_l69945_2c314e640a_0, local_t2p_l69946_358b3382a7_1, local_t2p_l69947_69204eeddf_2, local_t2p_l69948_f2f8f125bc_3, local_t2p_l69949_2c7ad4cece_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l69945_2c314e640a_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l69949_2c7ad4cece_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l69946_358b3382a7_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l69947_69204eeddf_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l69948_f2f8f125bc_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn____npm_cache_packages_40d85676dee7ae0556_263c46ae77(state, value_7, value_9, value_12, value_15, value_18)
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_c669f0dd51 = False
def fn____npm_cache_packages_40d85676dee7ae0556_c669f0dd51(state, local_t2p_l69974_a60060f447_0, local_t2p_l69975_b31dc469d8_1, local_t2p_l69976_f0be8734a2_2, local_t2p_l69977_5fe33e30f7_3, local_t2p_l69978_58e0ff1832_4, local_t2p_l69979_cb3f79d0f9_5):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_c669f0dd51"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_c669f0dd51, unit_1034c6c2af5e, unit_51fda80c043a, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_c669f0dd51:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_8 as unit_1034c6c2af5e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_c669f0dd51 = True
    with state._heap.frame(state, (local_t2p_l69974_a60060f447_0, local_t2p_l69975_b31dc469d8_1, local_t2p_l69976_f0be8734a2_2, local_t2p_l69977_5fe33e30f7_3, local_t2p_l69978_58e0ff1832_4, local_t2p_l69979_cb3f79d0f9_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("children")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l69980_b8500a6d3c_9 = value_9
                _roots.scopes[-1].append(local_t2p_l69980_b8500a6d3c_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l69980_b8500a6d3c_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l69980_b8500a6d3c_9
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l69979_cb3f79d0f9_5.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_17, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_22 = local_t2p_l69974_a60060f447_0.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("mapChildren")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_23, value_24)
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
                                value_29 = local_t2p_l69980_b8500a6d3c_9
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell("children")
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_30, value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell("")
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(1.0)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell("")
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(True)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(True)
                                _stmt_stack[-1].append(value_38)
                                def value_39():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_1034c6c2af5e.fn____npm_cache_packages_40d85676dee7ae0556_be436dfe80(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_39()
                                    return _Function(unit_1034c6c2af5e.fn____npm_cache_packages_40d85676dee7ae0556_be436dfe80, invoke, clone, state._function_code(unit_1034c6c2af5e.fn____npm_cache_packages_40d85676dee7ae0556_be436dfe80), (state, ))
                                value_40 = _roots.keep(value_39())
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_34, value_35, value_36, value_37, value_38, value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _roots.keep(_Vector([value_33, value_43], 2))
                                local_t2p_l69981_7a72573982_44 = _roots.bind(_Cell(value_44))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_46 = _roots.keep(local_t2p_l69981_7a72573982_44)
                            value_47 = value_46
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell("mapChildren")
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(True)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_26, value_28, value_48, value_49, value_50)
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l69982_943129bee6_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l69982_943129bee6_51)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = local_t2p_l69982_943129bee6_51
                    value_54 = _storage._copy_722c8d56560652(value_53, False)
                    _stmt_stack[-1].append(value_54)
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_55)
                    if value_56:
                        value_58 = local_t2p_l69982_943129bee6_51
                        value_59 = _storage._copy_722c8d56560652(value_58, False)
                        _stmt_stack[-1].append(value_59)
                        value_57 = value_59
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_60 = _Vector([], 0)
                                local_t2p_l69983_0688267e57_60 = _roots.bind(_Cell(value_60))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_62 = _roots.keep(local_t2p_l69983_0688267e57_60)
                            value_63 = value_62
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_64)
                        _stmt_stack[-1].append(value_65)
                        value_57 = value_65
                    value_66 = _roots.keep(value_57)
                _roots.operands[0].append(value_66)
                return value_66
            except (_Return, _Thrown) as _stmt_error:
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
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_67)
                return value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_333bd357ee = False
def fn____npm_cache_packages_40d85676dee7ae0556_333bd357ee(state, local_t2p_l70041_1d35272384_0, local_t2p_l70042_7ce3e393fe_1, local_t2p_l70043_74d23dc46e_2, local_t2p_l70044_b6158d6610_3):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_333bd357ee"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_333bd357ee, unit_4b9ea847849a, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_333bd357ee:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_4 as unit_4b9ea847849a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_333bd357ee = True
    with state._heap.frame(state, (local_t2p_l70041_1d35272384_0, local_t2p_l70042_7ce3e393fe_1, local_t2p_l70043_74d23dc46e_2, local_t2p_l70044_b6158d6610_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l70044_b6158d6610_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l70041_1d35272384_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l70042_7ce3e393fe_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l70043_74d23dc46e_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l70044_b6158d6610_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_4b9ea847849a.fn____npm_cache_packages_40d85676dee7ae0556_5817663586(state, value_6, value_9, value_12, value_15, value_20)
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_a73708d2fa = False
def fn____npm_cache_packages_40d85676dee7ae0556_a73708d2fa(state, local_t2p_l70207_199ed04eff_0, local_t2p_l70208_26c4b2229b_1, local_t2p_l70209_9deccd31d3_2, local_t2p_l70210_e5d3f60954_3, local_t2p_l70211_aff9dff48b_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_a73708d2fa"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_a73708d2fa, unit_51fda80c043a, unit_cb6774967185
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_a73708d2fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_0 as unit_cb6774967185
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_a73708d2fa = True
    with state._heap.frame(state, (local_t2p_l70207_199ed04eff_0, local_t2p_l70208_26c4b2229b_1, local_t2p_l70209_9deccd31d3_2, local_t2p_l70210_e5d3f60954_3, local_t2p_l70211_aff9dff48b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l70207_199ed04eff_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l70211_aff9dff48b_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l70208_26c4b2229b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l70209_9deccd31d3_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l70210_e5d3f60954_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l70211_aff9dff48b_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_cb6774967185.fn____npm_cache_packages_40d85676dee7ae0556_d7586a3884(state, value_7, value_9, value_12, value_15, value_18, value_23)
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_e8717ffe34 = False
def fn____npm_cache_packages_40d85676dee7ae0556_e8717ffe34(state, local_t2p_l70222_6af5a60c40_0, local_t2p_l70223_14b35d9661_1, local_t2p_l70224_9ece58bad3_2, local_t2p_l70225_d380bd5043_3, local_t2p_l70226_985d6c5b7a_4, local_t2p_l70227_4dff48de6e_5):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_e8717ffe34"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_e8717ffe34, unit_1dc316610b36, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_e8717ffe34:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_c as unit_1dc316610b36
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_e8717ffe34 = True
    with state._heap.frame(state, (local_t2p_l70222_6af5a60c40_0, local_t2p_l70223_14b35d9661_1, local_t2p_l70224_9ece58bad3_2, local_t2p_l70225_d380bd5043_3, local_t2p_l70226_985d6c5b7a_4, local_t2p_l70227_4dff48de6e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l70222_6af5a60c40_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l70223_14b35d9661_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l70227_4dff48de6e_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l70224_9ece58bad3_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l70225_d380bd5043_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l70226_985d6c5b7a_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l70227_4dff48de6e_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_ae6ba90142(state, value_8, value_10, value_12, value_15, value_18, value_21, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_55dfa55b1b = False
def fn____npm_cache_packages_40d85676dee7ae0556_55dfa55b1b(state, local_t2p_l70508_609083a69e_0, local_t2p_l70509_60c8abdad5_1, local_t2p_l70510_9697487fcd_2, local_t2p_l70511_94ea6bae9c_3, local_t2p_l70512_32a5ccfc1e_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_55dfa55b1b"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_55dfa55b1b, unit_4f305b13f833, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_55dfa55b1b:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_a as unit_4f305b13f833
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_55dfa55b1b = True
    with state._heap.frame(state, (local_t2p_l70508_609083a69e_0, local_t2p_l70509_60c8abdad5_1, local_t2p_l70510_9697487fcd_2, local_t2p_l70511_94ea6bae9c_3, local_t2p_l70512_32a5ccfc1e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l70508_609083a69e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l70512_32a5ccfc1e_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l70509_60c8abdad5_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l70510_9697487fcd_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l70511_94ea6bae9c_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l70512_32a5ccfc1e_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l70512_32a5ccfc1e_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l70512_32a5ccfc1e_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(2.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_4f305b13f833.fn____npm_cache_packages_40d85676dee7ae0556_bebbfa8e5c(state, value_7, value_9, value_12, value_15, value_18, value_23, value_28, value_33)
                _stmt_stack[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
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
