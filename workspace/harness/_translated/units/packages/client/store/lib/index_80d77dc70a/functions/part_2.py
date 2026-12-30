# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_t2p_m_6b754bb38b = False
def fn_packages_client_store_lib_index_js_t2p_m_6b754bb38b(state):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_m_6b754bb38b"
    global _linked_fn_packages_client_store_lib_index_js_t2p_m_6b754bb38b, unit_cd8f1bf3f4c0
    if not _linked_fn_packages_client_store_lib_index_js_t2p_m_6b754bb38b:
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        _linked_fn_packages_client_store_lib_index_js_t2p_m_6b754bb38b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_store_lib_index_js_t2p_f_45f9444bbc = False
def fn_packages_client_store_lib_index_js_t2p_f_45f9444bbc(state, local_t2p_l335_a902c26e78_0, local_t2p_l336_38fbb941ca_1, local_t2p_l337_e2a8cb9c5b_2, local_t2p_l338_73e917c1d2_3, local_t2p_l339_697156627f_4):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_45f9444bbc"
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_45f9444bbc, unit_4d89f1d7a209, unit_870c0fcb16d1, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_45f9444bbc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_b as unit_870c0fcb16d1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_store_lib_index_js_t2p_f_45f9444bbc = True
    with state._heap.frame(state, (local_t2p_l335_a902c26e78_0, local_t2p_l336_38fbb941ca_1, local_t2p_l337_e2a8cb9c5b_2, local_t2p_l338_73e917c1d2_3, local_t2p_l339_697156627f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l335_a902c26e78_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l340_8671252379_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l340_8671252379_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l340_8671252379_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "add"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l341_e05c5baa67_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l341_e05c5baa67_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l340_8671252379_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l341_e05c5baa67_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l342_b343c6b969_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l342_b343c6b969_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l342_b343c6b969_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l340_8671252379_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l341_e05c5baa67_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = local_t2p_l339_697156627f_4.get()
                            value_30 = _Cell(value_29)
                            value_31 = _Vector([value_30], 1)
                            local_t2p_l343_a5205c3b57_31 = _roots.bind(_Cell(value_31))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l343_a5205c3b57_31)
                        value_34 = value_33
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = value_36
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = _Cell("")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(0.0)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("() => {\n\t\t\t\tlisteners.delete(fn);\n\t\t\t}")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(False)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l335_a902c26e78_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l339_697156627f_4.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_870c0fcb16d1.fn_packages_client_store_lib_index_js_t2p_c_9c240aa4f7(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture1.get()
                        value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                        value_52 = _Cell(value_51)
                        return value_47(value_49, value_52)
                    return _Function(unit_870c0fcb16d1.fn_packages_client_store_lib_index_js_t2p_c_9c240aa4f7, invoke, clone, state._function_code(unit_870c0fcb16d1.fn_packages_client_store_lib_index_js_t2p_c_9c240aa4f7), (state, capture0, capture1,))
                value_53 = _roots.keep(value_47(value_44, value_46))
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_38, value_39, value_40, value_41, value_42, value_54)
                _stmt_stack[-1].append(value_55)
                _roots.operands[0].append(value_55)
                return value_55
            except (_Return, _Thrown) as _stmt_error:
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
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_56)
                return value_56
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_92fcba791f = False
def fn_packages_client_store_lib_index_js_t2p_f_92fcba791f(state, local_t2p_l520_24a0ed1c81_0, local_t2p_l521_fb7dbd9e24_1, local_t2p_l522_60f1e343f3_2, local_t2p_l523_dc52ff6926_3, local_t2p_l524_fe15ee999e_4, local_t2p_l525_a3d70e171d_5):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_92fcba791f"
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_92fcba791f, unit_0512a5b21d7f, unit_232313f05355, unit_3d0c4d3b503e, unit_49228ae20139, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_8503b917afb1, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a2b21822952d, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_dd5ac2d3ca7d, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_92fcba791f:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_9 as unit_0512a5b21d7f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_d as unit_49228ae20139
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_7 as unit_8503b917afb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_4 as unit_a2b21822952d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_3 as unit_dd5ac2d3ca7d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_store_lib_index_js_t2p_f_92fcba791f = True
    with state._heap.frame(state, (local_t2p_l520_24a0ed1c81_0, local_t2p_l521_fb7dbd9e24_1, local_t2p_l522_60f1e343f3_2, local_t2p_l523_dc52ff6926_3, local_t2p_l524_fe15ee999e_4, local_t2p_l525_a3d70e171d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("persistKey")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l526_573d1a5220_9 = value_9
                _roots.scopes[-1].append(local_t2p_l526_573d1a5220_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("store")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l527_e0c5459c24_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("actions")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l528_c499f3437c_17 = _roots.bind(_Cell(value_17))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l526_573d1a5220_9
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l520_24a0ed1c81_0.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("persist")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                with _roots.heap.scope_context:
                    try:
                        value_26 = 0.0
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_28)
                    value_29 = value_28
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_25, value_30)
                value_32 = value_31
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_34)
                if value_35:
                    with _roots.heap.scope_context:
                        try:
                            value_37 = 0.0
                            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_37,))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_39)
                        value_40 = value_39
                    value_36 = value_40
                else:
                    value_41 = local_t2p_l525_a3d70e171d_5.get()
                    _stmt_stack[-1].append(value_41)
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    with _roots.heap.scope_context:
                        try:
                            value_43 = 0.0
                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_43,))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_45)
                        value_46 = value_45
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_42, value_47)
                    value_49 = value_48
                    value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
                    _stmt_stack[-1].append(value_50)
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_51)
                    if value_52:
                        value_54 = local_t2p_l520_24a0ed1c81_0.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell("persist")
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_55, value_56)
                        _stmt_stack[-1].append(value_57)
                        value_53 = value_57
                    else:
                        value_58 = ""
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l520_24a0ed1c81_0.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell("persist")
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_62, value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_60, value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = "."
                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = local_t2p_l525_a3d70e171d_5.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = ""
                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_76, value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_72, value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_69, value_83)
                        _stmt_stack[-1].append(value_84)
                        value_53 = value_84
                    value_36 = value_53
                value_85 = _Cell(value_36)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_85)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_87 = local_t2p_l527_e0c5459c24_13.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell("packages_client_store_lib_index_js:3584")
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell("createSnapshotStore")
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(2.0)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell("function createSnapshotStore(init, opts) {\n\tconst withSelector = subscribeWithSelector(() => init);\n\tconst api = createStore()(withSelector);\n\tif (opts?.persist) attachPersistence(api, opts.persist.name);\n\tlet subscribe = (fn) => api.subscribe(() => {\n\t\tnotifySubscribers([fn], \"[client-store]\");\n\t});\n\tif (opts?.flush === \"raf\") {\n\t\tconst listeners = /* @__PURE__ */ new Set();\n\t\tconst flush = rafBatch(() => {\n\t\t\tnotifySubscribers(listeners, \"[client-store]\");\n\t\t});\n\t\tapi.subscribe(flush);\n\t\tsubscribe = (fn) => {\n\t\t\tlisteners.add(fn);\n\t\t\treturn () => {\n\t\t\t\tlisteners.delete(fn);\n\t\t\t};\n\t\t};\n\t}\n\treturn {\n\t\tgetSnapshot: () => api.getState(),\n\t\tsubscribe: (fn) => subscribe(fn),\n\t\tupdate: (mutator) => {\n\t\t\tapi.setState(produce(api.getState(), (draft) => {\n\t\t\t\tmutator(draft);\n\t\t\t}), true);\n\t\t},\n\t\tset: (next) => {\n\t\t\tapi.setState(devFreeze(next), true);\n\t\t}\n\t};\n}")
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(True)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(True)
                _stmt_stack[-1].append(value_94)
                def value_95():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_c_458a904c06(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_95()
                    return _Function(unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_c_458a904c06, invoke, clone, state._function_code(unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_c_458a904c06), (state, ))
                value_96 = _roots.keep(value_95())
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_89, value_90, value_91, value_92, value_93, value_94, value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_102 = local_t2p_l520_24a0ed1c81_0.get()
                                local_t2p_l529_e1ecbfe862_102 = value_102
                                _roots.scopes[-1].append(local_t2p_l529_e1ecbfe862_102)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_104 = local_t2p_l529_e1ecbfe862_102
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = "init"
                                value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                                _stmt_stack[-1].append(value_107)
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_105, value_108)
                                _stmt_stack[-1].append(value_109)
                                local_t2p_l530_ba9203539e_109 = value_109
                                _roots.scopes[-1].append(local_t2p_l530_ba9203539e_109)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_111 = local_t2p_l529_e1ecbfe862_102
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = local_t2p_l530_ba9203539e_109
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_112, value_114)
                                _stmt_stack[-1].append(value_115)
                                local_t2p_l531_fc838e851f_115 = value_115
                                _roots.scopes[-1].append(local_t2p_l531_fc838e851f_115)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_117 = local_t2p_l531_fc838e851f_115
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = local_t2p_l529_e1ecbfe862_102
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = local_t2p_l530_ba9203539e_109
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            with _roots.heap.scope_context:
                                try:
                                    value_123 = _Vector([], 0)
                                    local_t2p_l532_691e756ac2_123 = _roots.bind(_Cell(value_123))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_125 = _roots.keep(local_t2p_l532_691e756ac2_123)
                                value_126 = value_125
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_118, value_120, value_122, value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = value_128
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = local_t2p_l526_573d1a5220_9
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        with _roots.heap.scope_context:
                            try:
                                value_135 = 0.0
                                value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_135,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_137)
                            value_138 = value_137
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_134, value_139)
                        value_141 = not (value_140)
                        value_142 = value_141
                        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_142,))
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_144)
                        if value_145:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_147 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_147)
                                    local_t2p_l533_ecda6dd5e5_147 = value_147
                                    _roots.scopes[-1].append(local_t2p_l533_ecda6dd5e5_147)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_149 = local_t2p_l533_ecda6dd5e5_147
                                    value_150 = _Cell(value_149)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell("persist")
                                    _stmt_stack[-1].append(value_151)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_152 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_152)
                                            local_t2p_l534_4bfc2a95c8_152 = value_152
                                            _roots.scopes[-1].append(local_t2p_l534_4bfc2a95c8_152)
                                        with _roots.heap.statement_context:
                                            value_154 = local_t2p_l534_4bfc2a95c8_152
                                            value_155 = _Cell(value_154)
                                            _stmt_stack[-1].append(value_155)
                                            value_156 = _Cell("name")
                                            _stmt_stack[-1].append(value_156)
                                            value_157 = local_t2p_l526_573d1a5220_9
                                            value_158 = _Cell(value_157)
                                            _stmt_stack[-1].append(value_158)
                                            value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158)
                                            _stmt_stack[-1].append(value_159)
                                            value_160 = _Cell(value_159)
                                            _stmt_stack[-1].append(value_160)
                                            value_161 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_155, value_156, value_160)
                                        value_162 = local_t2p_l534_4bfc2a95c8_152
                                        value_163 = value_162
                                    value_164 = _Cell(value_163)
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_150, value_151, value_164)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_166 = local_t2p_l533_ecda6dd5e5_147
                                value_167 = value_166
                            value_146 = value_167
                        else:
                            with _roots.heap.scope_context:
                                try:
                                    value_168 = 0.0
                                    value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_168,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_170)
                                value_171 = value_170
                            value_146 = value_171
                        value_172 = _Cell(value_146)
                        _stmt_stack[-1].append(value_172)
                        value_173 = _roots.keep(_Vector([value_130, value_172], 2))
                        local_t2p_l535_ce7ac7303c_173 = _roots.bind(_Cell(value_173))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_175 = _roots.keep(local_t2p_l535_ce7ac7303c_173)
                    value_176 = value_175
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell("createSnapshotStore")
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(True)
                _stmt_stack[-1].append(value_179)
                value_180 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_99, value_101, value_177, value_178, value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_88, value_181)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_183 = local_t2p_l528_c499f3437c_17.get()
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_185 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_185)
                        local_t2p_l536_9efe786c56_185 = value_185
                        _roots.scopes[-1].append(local_t2p_l536_9efe786c56_185)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_187 = local_t2p_l536_9efe786c56_185
                    value_188 = value_187
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_184, value_189)
            except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_191 = _Cell("Object")
                                _stmt_stack[-1].append(value_191)
                                value_192 = _Cell(True)
                                _stmt_stack[-1].append(value_192)
                                value_193 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_191, value_192)
                                _stmt_stack[-1].append(value_193)
                                local_t2p_l537_b6bbef3564_193 = value_193
                                _roots.scopes[-1].append(local_t2p_l537_b6bbef3564_193)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_195 = local_t2p_l537_b6bbef3564_193
                                value_196 = _Cell(value_195)
                                _stmt_stack[-1].append(value_196)
                                value_197 = "keys"
                                value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_197,))
                                _stmt_stack[-1].append(value_198)
                                value_199 = _Cell(value_198)
                                _stmt_stack[-1].append(value_199)
                                value_200 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_196, value_199)
                                _stmt_stack[-1].append(value_200)
                                local_t2p_l538_5b7157ca52_200 = value_200
                                _roots.scopes[-1].append(local_t2p_l538_5b7157ca52_200)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_202 = local_t2p_l537_b6bbef3564_193
                                value_203 = _Cell(value_202)
                                _stmt_stack[-1].append(value_203)
                                value_204 = local_t2p_l538_5b7157ca52_200
                                value_205 = _Cell(value_204)
                                _stmt_stack[-1].append(value_205)
                                value_206 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_203, value_205)
                                _stmt_stack[-1].append(value_206)
                                local_t2p_l539_8d81df9e6d_206 = value_206
                                _roots.scopes[-1].append(local_t2p_l539_8d81df9e6d_206)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_208 = local_t2p_l539_8d81df9e6d_206
                            value_209 = _Cell(value_208)
                            _stmt_stack[-1].append(value_209)
                            value_210 = local_t2p_l537_b6bbef3564_193
                            value_211 = _Cell(value_210)
                            _stmt_stack[-1].append(value_211)
                            value_212 = local_t2p_l538_5b7157ca52_200
                            value_213 = _Cell(value_212)
                            _stmt_stack[-1].append(value_213)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_214 = local_t2p_l520_24a0ed1c81_0.get()
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = _Cell(value_214)
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = _Cell("actions")
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_215, value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = _Cell(value_217)
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = _roots.keep(_Vector([value_218], 1))
                                    local_t2p_l540_bee0969299_219 = _roots.bind(_Cell(value_219))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_221 = _roots.keep(local_t2p_l540_bee0969299_219)
                                value_222 = value_221
                            value_223 = _Cell(value_222)
                            _stmt_stack[-1].append(value_223)
                            value_224 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_209, value_211, value_213, value_223)
                            _stmt_stack[-1].append(value_224)
                            value_225 = value_224
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_226)
                        _stmt_stack[-1].append(value_227)
                        local_t2p_l541_21c83f85b0_227 = _roots.bind(_Cell(value_227))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_229 = local_t2p_l541_21c83f85b0_227.get()
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = _Cell(0.0)
                        _stmt_stack[-1].append(value_231)
                        value_232 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_230, value_231)
                        local_t2p_l542_38d677de85_232 = value_232
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_234 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_236 = local_t2p_l542_38d677de85_232
                                            value_237 = value_236 >= 0.0
                                            value_238 = value_237
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_238:
                                            break
                                        try:
                                            def value_239():
                                                nonlocal local_t2p_l542_38d677de85_232
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_240 = local_t2p_l541_21c83f85b0_227.get()
                                                        _stmt_stack[-1].append(value_240)
                                                        value_241 = _Cell(value_240)
                                                        _stmt_stack[-1].append(value_241)
                                                        value_242 = local_t2p_l542_38d677de85_232
                                                        value_243 = _Cell(value_242)
                                                        _stmt_stack[-1].append(value_243)
                                                        value_244 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_241, value_243)
                                                        _stmt_stack[-1].append(value_244)
                                                        value_245 = _Cell(value_244)
                                                        _stmt_stack[-1].append(value_245)
                                                        value_246 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_245)
                                                        local_t2p_l543_2f6cc98940_246 = value_246
                                                    with _roots.heap.statement_context:
                                                        value_248 = _Cell("mutate")
                                                        _stmt_stack[-1].append(value_248)
                                                        value_249 = _Cell(False)
                                                        _stmt_stack[-1].append(value_249)
                                                        value_250 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_248, value_249)
                                                        _stmt_stack[-1].append(value_250)
                                                        local_t2p_l544_4bfd037262_250 = value_250
                                                        _roots.scopes[-1].append(local_t2p_l544_4bfd037262_250)
                                                    with _roots.heap.statement_context:
                                                        value_252 = local_t2p_l544_4bfd037262_250
                                                        value_253 = _Cell(value_252)
                                                        _stmt_stack[-1].append(value_253)
                                                        value_254 = local_t2p_l520_24a0ed1c81_0.get()
                                                        _stmt_stack[-1].append(value_254)
                                                        value_255 = _Cell(value_254)
                                                        _stmt_stack[-1].append(value_255)
                                                        value_256 = _Cell("actions")
                                                        _stmt_stack[-1].append(value_256)
                                                        value_257 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_255, value_256)
                                                        _stmt_stack[-1].append(value_257)
                                                        value_258 = _Cell(value_257)
                                                        _stmt_stack[-1].append(value_258)
                                                        value_259 = local_t2p_l543_2f6cc98940_246
                                                        value_260 = value_259
                                                        value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_260,))
                                                        _stmt_stack[-1].append(value_261)
                                                        value_262 = _Cell(value_261)
                                                        _stmt_stack[-1].append(value_262)
                                                        value_263 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_258, value_262)
                                                        _stmt_stack[-1].append(value_263)
                                                        value_264 = _Cell(value_263)
                                                        _stmt_stack[-1].append(value_264)
                                                        value_265 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_253, value_264)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_266 = local_t2p_l528_c499f3437c_17.get()
                                                                _stmt_stack[-1].append(value_266)
                                                                value_267 = _Cell(value_266)
                                                                _stmt_stack[-1].append(value_267)
                                                                value_268 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_267)
                                                                _stmt_stack[-1].append(value_268)
                                                                local_t2p_l545_923cc8f8e1_268 = value_268
                                                                _roots.scopes[-1].append(local_t2p_l545_923cc8f8e1_268)
                                                            try:
                                                                value_270 = local_t2p_l543_2f6cc98940_246
                                                                value_271 = value_270
                                                                value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_271,))
                                                                local_t2p_l546_a6850d7b55_272 = value_272
                                                                _roots.scopes[-1].append(local_t2p_l546_a6850d7b55_272)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_274 = _Cell("")
                                                                    _stmt_stack[-1].append(value_274)
                                                                    value_275 = _Cell(0.0)
                                                                    _stmt_stack[-1].append(value_275)
                                                                    value_276 = _Cell("(...params) => {\n\t\t\t\t\tstore.update((draft) => {\n\t\t\t\t\t\tmutate(draft, ...params);\n\t\t\t\t\t});\n\t\t\t\t}")
                                                                    _stmt_stack[-1].append(value_276)
                                                                    value_277 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_277)
                                                                    value_278 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_278)
                                                                    value_279 = local_t2p_l527_e0c5459c24_13.get()
                                                                    _stmt_stack[-1].append(value_279)
                                                                    value_280 = _Cell(value_279)
                                                                    _stmt_stack[-1].append(value_280)
                                                                    value_281 = local_t2p_l544_4bfd037262_250
                                                                    value_282 = _Cell(value_281)
                                                                    _stmt_stack[-1].append(value_282)
                                                                    def value_283(capture0, capture1):
                                                                        def invoke(argument2, argument3, argument4, argument5):
                                                                            return unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_0b44e1867b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                        def clone():
                                                                            value_284 = capture0.get()
                                                                            value_285 = _Cell(value_284)
                                                                            value_286 = capture1.get()
                                                                            value_287 = _Cell(value_286)
                                                                            return value_283(value_285, value_287)
                                                                        return _Function(unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_0b44e1867b, invoke, clone, state._function_code(unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_0b44e1867b), (state, capture0, capture1,))
                                                                    value_288 = _roots.keep(value_283(value_280, value_282))
                                                                    value_289 = _Cell(value_288)
                                                                    _stmt_stack[-1].append(value_289)
                                                                    value_290 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_274, value_275, value_276, value_277, value_278, value_289)
                                                                    _stmt_stack[-1].append(value_290)
                                                                    local_t2p_l547_9596fa1b52_290 = value_290
                                                                    _roots.scopes[-1].append(local_t2p_l547_9596fa1b52_290)
                                                                with _roots.heap.statement_context:
                                                                    value_292 = local_t2p_l545_923cc8f8e1_268
                                                                    value_293 = _Cell(value_292)
                                                                    _stmt_stack[-1].append(value_293)
                                                                    value_294 = local_t2p_l546_a6850d7b55_272
                                                                    value_295 = _Cell(value_294)
                                                                    _stmt_stack[-1].append(value_295)
                                                                    value_296 = local_t2p_l547_9596fa1b52_290
                                                                    value_297 = _Cell(value_296)
                                                                    _stmt_stack[-1].append(value_297)
                                                                    value_298 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_298)
                                                                    value_299 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_293, value_295, value_297, value_298)
                                                                value_300 = local_t2p_l547_9596fa1b52_290
                                                                value_301 = value_300
                                                            value_302 = _roots.keep(value_301)
                                            value_239()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_303():
                                                nonlocal local_t2p_l542_38d677de85_232
                                                _stmt_stack.append([])
                                                try:
                                                    value_304 = local_t2p_l541_21c83f85b0_227.get()
                                                    _stmt_stack[-1].append(value_304)
                                                    value_305 = _Cell(value_304)
                                                    _stmt_stack[-1].append(value_305)
                                                    value_306 = local_t2p_l542_38d677de85_232
                                                    value_307 = value_306 + 1.0
                                                    value_308 = _Cell(value_307)
                                                    _stmt_stack[-1].append(value_308)
                                                    value_309 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_305, value_308)
                                                    local_t2p_l542_38d677de85_232 = value_309
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_303()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_235:
                                if value_235.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l548_ea772ff224_309 = _roots.bind(_Cell(value_235.value))
                                        with _roots.heap.statement_context:
                                            value_311 = None
                                            try:
                                                try:
                                                    def value_313():
                                                        nonlocal local_t2p_l542_38d677de85_232
                                                        with _roots.heap.statement_context:
                                                            value_314 = local_t2p_l541_21c83f85b0_227.get()
                                                            _stmt_stack[-1].append(value_314)
                                                            value_315 = _Cell(value_314)
                                                            _stmt_stack[-1].append(value_315)
                                                            value_316 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_315)
                                                    value_313()
                                                except _Thrown as value_312:
                                                    if value_312.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l549_ee579b0f4e_316 = _roots.bind(_Cell(value_312.value))
                                                    else:
                                                        raise
                                            except BaseException as value_312:
                                                value_311 = value_312
                                            if not isinstance(value_311, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_311):
                                                        pass
                                                except BaseException as value_312:
                                                    value_311 = value_312
                                            if value_311 is not None:
                                                raise value_311
                                        _stmt_stack.append([])
                                        try:
                                            value_318 = local_t2p_l548_ea772ff224_309.get()
                                            _stmt_stack[-1].append(value_318)
                                            raise _Thrown("_exception_e18b50ad06c684", value_318, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                    raise
                        except BaseException as value_235:
                            value_234 = value_235
                        if not isinstance(value_234, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_234):
                                    _stmt_stack.append([])
                                    try:
                                        value_319 = local_t2p_l541_21c83f85b0_227.get()
                                        _stmt_stack[-1].append(value_319)
                                        value_320 = _Cell(value_319)
                                        _stmt_stack[-1].append(value_320)
                                        value_321 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_320)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_235:
                                value_234 = value_235
                        if value_234 is not None:
                            raise value_234
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_322 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_322)
                        local_t2p_l550_f2642d36b1_322 = value_322
                        _roots.scopes[-1].append(local_t2p_l550_f2642d36b1_322)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_324 = local_t2p_l550_f2642d36b1_322
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        value_326 = _Cell("actions")
                        _stmt_stack[-1].append(value_326)
                        value_327 = local_t2p_l528_c499f3437c_17.get()
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_328)
                        _stmt_stack[-1].append(value_329)
                        value_330 = _Cell(value_329)
                        _stmt_stack[-1].append(value_330)
                        value_331 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_325, value_326, value_330)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_332 = local_t2p_l550_f2642d36b1_322
                        value_333 = _Cell(value_332)
                        _stmt_stack[-1].append(value_333)
                        value_334 = _Cell("getSnapshot")
                        _stmt_stack[-1].append(value_334)
                        value_335 = _Cell("getSnapshot")
                        _stmt_stack[-1].append(value_335)
                        value_336 = _Cell(0.0)
                        _stmt_stack[-1].append(value_336)
                        value_337 = _Cell("() => store.getSnapshot()")
                        _stmt_stack[-1].append(value_337)
                        value_338 = _Cell(False)
                        _stmt_stack[-1].append(value_338)
                        value_339 = _Cell(True)
                        _stmt_stack[-1].append(value_339)
                        value_340 = local_t2p_l527_e0c5459c24_13.get()
                        _stmt_stack[-1].append(value_340)
                        value_341 = _Cell(value_340)
                        _stmt_stack[-1].append(value_341)
                        def value_342(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_9dd8b86fe3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_343 = capture0.get()
                                value_344 = _Cell(value_343)
                                return value_342(value_344)
                            return _Function(unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_9dd8b86fe3, invoke, clone, state._function_code(unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_9dd8b86fe3), (state, capture0,))
                        value_345 = _roots.keep(value_342(value_341))
                        value_346 = _Cell(value_345)
                        _stmt_stack[-1].append(value_346)
                        value_347 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_335, value_336, value_337, value_338, value_339, value_346)
                        _stmt_stack[-1].append(value_347)
                        value_348 = _Cell(value_347)
                        _stmt_stack[-1].append(value_348)
                        value_349 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_333, value_334, value_348)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_350 = local_t2p_l550_f2642d36b1_322
                        value_351 = _Cell(value_350)
                        _stmt_stack[-1].append(value_351)
                        value_352 = _Cell("subscribe")
                        _stmt_stack[-1].append(value_352)
                        value_353 = _Cell("subscribe")
                        _stmt_stack[-1].append(value_353)
                        value_354 = _Cell(1.0)
                        _stmt_stack[-1].append(value_354)
                        value_355 = _Cell("(fn) => store.subscribe(fn)")
                        _stmt_stack[-1].append(value_355)
                        value_356 = _Cell(False)
                        _stmt_stack[-1].append(value_356)
                        value_357 = _Cell(True)
                        _stmt_stack[-1].append(value_357)
                        value_358 = local_t2p_l527_e0c5459c24_13.get()
                        _stmt_stack[-1].append(value_358)
                        value_359 = _Cell(value_358)
                        _stmt_stack[-1].append(value_359)
                        def value_360(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_5679a2b8a5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_361 = capture0.get()
                                value_362 = _Cell(value_361)
                                return value_360(value_362)
                            return _Function(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_5679a2b8a5, invoke, clone, state._function_code(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_5679a2b8a5), (state, capture0,))
                        value_363 = _roots.keep(value_360(value_359))
                        value_364 = _Cell(value_363)
                        _stmt_stack[-1].append(value_364)
                        value_365 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_353, value_354, value_355, value_356, value_357, value_364)
                        _stmt_stack[-1].append(value_365)
                        value_366 = _Cell(value_365)
                        _stmt_stack[-1].append(value_366)
                        value_367 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_351, value_352, value_366)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_368 = local_t2p_l550_f2642d36b1_322
                        value_369 = _Cell(value_368)
                        _stmt_stack[-1].append(value_369)
                        value_370 = _Cell("store")
                        _stmt_stack[-1].append(value_370)
                        value_371 = local_t2p_l527_e0c5459c24_13.get()
                        _stmt_stack[-1].append(value_371)
                        value_372 = _Cell(value_371)
                        _stmt_stack[-1].append(value_372)
                        value_373 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_372)
                        _stmt_stack[-1].append(value_373)
                        value_374 = _Cell(value_373)
                        _stmt_stack[-1].append(value_374)
                        value_375 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_369, value_370, value_374)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_376 = local_t2p_l550_f2642d36b1_322
                        value_377 = _Cell(value_376)
                        _stmt_stack[-1].append(value_377)
                        value_378 = _Cell("clearPersisted")
                        _stmt_stack[-1].append(value_378)
                        value_379 = _Cell("clearPersisted")
                        _stmt_stack[-1].append(value_379)
                        value_380 = _Cell(0.0)
                        _stmt_stack[-1].append(value_380)
                        value_381 = _Cell("() => {\n\t\t\t\t\tif (persistKey === void 0 || typeof localStorage === \"undefined\") return;\n\t\t\t\t\ttry {\n\t\t\t\t\t\tlocalStorage.removeItem(persistKey);\n\t\t\t\t\t} catch (_storageUnavailable) {}\n\t\t\t\t}")
                        _stmt_stack[-1].append(value_381)
                        value_382 = _Cell(False)
                        _stmt_stack[-1].append(value_382)
                        value_383 = _Cell(True)
                        _stmt_stack[-1].append(value_383)
                        value_384 = local_t2p_l526_573d1a5220_9
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        def value_386(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_a2b21822952d.fn_packages_client_store_lib_index_js_t2p_c_e5625d37f4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_387 = capture0.get()
                                value_388 = _Cell(value_387)
                                return value_386(value_388)
                            return _Function(unit_a2b21822952d.fn_packages_client_store_lib_index_js_t2p_c_e5625d37f4, invoke, clone, state._function_code(unit_a2b21822952d.fn_packages_client_store_lib_index_js_t2p_c_e5625d37f4), (state, capture0,))
                        value_389 = _roots.keep(value_386(value_385))
                        value_390 = _Cell(value_389)
                        _stmt_stack[-1].append(value_390)
                        value_391 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_379, value_380, value_381, value_382, value_383, value_390)
                        _stmt_stack[-1].append(value_391)
                        value_392 = _Cell(value_391)
                        _stmt_stack[-1].append(value_392)
                        value_393 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_377, value_378, value_392)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_394 = local_t2p_l550_f2642d36b1_322
                    value_395 = value_394
                raise _Return(value_395)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_396)
                raise _Return(value_396)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_store_lib_index_js_t2p_f_ede81fa1f8 = False
def fn_packages_client_store_lib_index_js_t2p_f_ede81fa1f8(state, local_t2p_l592_8741627745_0, local_t2p_l593_49880a0aff_1, local_t2p_l594_2eb9e74e20_2, local_t2p_l595_702cd2a90c_3):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_ede81fa1f8"
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_ede81fa1f8, unit_0512a5b21d7f, unit_36328be6458a, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_8503b917afb1, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_ffed12fb0b28
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_ede81fa1f8:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_9 as unit_0512a5b21d7f
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_1 as unit_36328be6458a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_7 as unit_8503b917afb1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_f as unit_ffed12fb0b28
        _linked_fn_packages_client_store_lib_index_js_t2p_f_ede81fa1f8 = True
    with state._heap.frame(state, (local_t2p_l592_8741627745_0, local_t2p_l593_49880a0aff_1, local_t2p_l594_2eb9e74e20_2, local_t2p_l595_702cd2a90c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("Object")
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(True)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l596_a29b823e1a_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l596_a29b823e1a_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l596_a29b823e1a_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "defineProperties"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l597_1c17ea01e4_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l597_1c17ea01e4_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l596_a29b823e1a_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l597_1c17ea01e4_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l598_9c43c683aa_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l598_9c43c683aa_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l598_9c43c683aa_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l596_a29b823e1a_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l597_1c17ea01e4_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_28 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_28)
                                    local_t2p_l599_5709d435a3_28 = value_28
                                    _roots.scopes[-1].append(local_t2p_l599_5709d435a3_28)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_30 = local_t2p_l599_5709d435a3_28
                                value_31 = value_30
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_33 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_33)
                                    local_t2p_l600_fe6a3b0fe8_33 = value_33
                                    _roots.scopes[-1].append(local_t2p_l600_fe6a3b0fe8_33)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_35 = local_t2p_l600_fe6a3b0fe8_33
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell("createSnapshotStore")
                                    _stmt_stack[-1].append(value_37)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_38 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_38)
                                            local_t2p_l601_17bd24895f_38 = value_38
                                            _roots.scopes[-1].append(local_t2p_l601_17bd24895f_38)
                                        with _roots.heap.statement_context:
                                            value_40 = local_t2p_l601_17bd24895f_38
                                            value_41 = _Cell(value_40)
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = _Cell("enumerable")
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = True
                                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = _Cell(value_44)
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_41, value_42, value_45)
                                        with _roots.heap.statement_context:
                                            value_47 = local_t2p_l601_17bd24895f_38
                                            value_48 = _Cell(value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = _Cell("get")
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = _Cell("get")
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_51)
                                            value_52 = _Cell("() => createSnapshotStore")
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = _Cell(False)
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = _Cell(True)
                                            _stmt_stack[-1].append(value_54)
                                            def value_55():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_36328be6458a.fn_packages_client_store_lib_index_js_t2p_c_9bdd51fc0f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_55()
                                                return _Function(unit_36328be6458a.fn_packages_client_store_lib_index_js_t2p_c_9bdd51fc0f, invoke, clone, state._function_code(unit_36328be6458a.fn_packages_client_store_lib_index_js_t2p_c_9bdd51fc0f), (state, ))
                                            value_56 = _roots.keep(value_55())
                                            value_57 = _Cell(value_56)
                                            _stmt_stack[-1].append(value_57)
                                            value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_50, value_51, value_52, value_53, value_54, value_57)
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = _Cell(value_58)
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_48, value_49, value_59)
                                        value_61 = local_t2p_l601_17bd24895f_38
                                        value_62 = value_61
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_36, value_37, value_63)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_65 = local_t2p_l600_fe6a3b0fe8_33
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell("defineStore")
                                    _stmt_stack[-1].append(value_67)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_68 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_68)
                                            local_t2p_l602_35ad8f350d_68 = value_68
                                            _roots.scopes[-1].append(local_t2p_l602_35ad8f350d_68)
                                        with _roots.heap.statement_context:
                                            value_70 = local_t2p_l602_35ad8f350d_68
                                            value_71 = _Cell(value_70)
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = _Cell("enumerable")
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = True
                                            value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_73,))
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = _Cell(value_74)
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_71, value_72, value_75)
                                        with _roots.heap.statement_context:
                                            value_77 = local_t2p_l602_35ad8f350d_68
                                            value_78 = _Cell(value_77)
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = _Cell("get")
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = _Cell("get")
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = _Cell("() => defineStore")
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _Cell(False)
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = _Cell(True)
                                            _stmt_stack[-1].append(value_84)
                                            def value_85():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_9260e7c274(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_85()
                                                return _Function(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_9260e7c274, invoke, clone, state._function_code(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_9260e7c274), (state, ))
                                            value_86 = _roots.keep(value_85())
                                            value_87 = _Cell(value_86)
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_80, value_81, value_82, value_83, value_84, value_87)
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = _Cell(value_88)
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_78, value_79, value_89)
                                        value_91 = local_t2p_l602_35ad8f350d_68
                                        value_92 = value_91
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_66, value_67, value_93)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l600_fe6a3b0fe8_33
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell("notifySubscribers")
                                    _stmt_stack[-1].append(value_97)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_98 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_98)
                                            local_t2p_l603_659002e41b_98 = value_98
                                            _roots.scopes[-1].append(local_t2p_l603_659002e41b_98)
                                        with _roots.heap.statement_context:
                                            value_100 = local_t2p_l603_659002e41b_98
                                            value_101 = _Cell(value_100)
                                            _stmt_stack[-1].append(value_101)
                                            value_102 = _Cell("enumerable")
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = True
                                            value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_103,))
                                            _stmt_stack[-1].append(value_104)
                                            value_105 = _Cell(value_104)
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_101, value_102, value_105)
                                        with _roots.heap.statement_context:
                                            value_107 = local_t2p_l603_659002e41b_98
                                            value_108 = _Cell(value_107)
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = _Cell("get")
                                            _stmt_stack[-1].append(value_109)
                                            value_110 = _Cell("get")
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = _Cell("() => notifySubscribers")
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = _Cell(False)
                                            _stmt_stack[-1].append(value_113)
                                            value_114 = _Cell(True)
                                            _stmt_stack[-1].append(value_114)
                                            def value_115():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_c_5e8d8ab062(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_115()
                                                return _Function(unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_c_5e8d8ab062, invoke, clone, state._function_code(unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_c_5e8d8ab062), (state, ))
                                            value_116 = _roots.keep(value_115())
                                            value_117 = _Cell(value_116)
                                            _stmt_stack[-1].append(value_117)
                                            value_118 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_110, value_111, value_112, value_113, value_114, value_117)
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = _Cell(value_118)
                                            _stmt_stack[-1].append(value_119)
                                            value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_108, value_109, value_119)
                                        value_121 = local_t2p_l603_659002e41b_98
                                        value_122 = value_121
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_96, value_97, value_123)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_125 = local_t2p_l600_fe6a3b0fe8_33
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell("shallowEqual")
                                    _stmt_stack[-1].append(value_127)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_128 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_128)
                                            local_t2p_l604_5c73495b6a_128 = value_128
                                            _roots.scopes[-1].append(local_t2p_l604_5c73495b6a_128)
                                        with _roots.heap.statement_context:
                                            value_130 = local_t2p_l604_5c73495b6a_128
                                            value_131 = _Cell(value_130)
                                            _stmt_stack[-1].append(value_131)
                                            value_132 = _Cell("enumerable")
                                            _stmt_stack[-1].append(value_132)
                                            value_133 = True
                                            value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_133,))
                                            _stmt_stack[-1].append(value_134)
                                            value_135 = _Cell(value_134)
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_131, value_132, value_135)
                                        with _roots.heap.statement_context:
                                            value_137 = local_t2p_l604_5c73495b6a_128
                                            value_138 = _Cell(value_137)
                                            _stmt_stack[-1].append(value_138)
                                            value_139 = _Cell("get")
                                            _stmt_stack[-1].append(value_139)
                                            value_140 = _Cell("get")
                                            _stmt_stack[-1].append(value_140)
                                            value_141 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_141)
                                            value_142 = _Cell("() => shallowEqual")
                                            _stmt_stack[-1].append(value_142)
                                            value_143 = _Cell(False)
                                            _stmt_stack[-1].append(value_143)
                                            value_144 = _Cell(True)
                                            _stmt_stack[-1].append(value_144)
                                            def value_145():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_c_7633315c7b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_145()
                                                return _Function(unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_c_7633315c7b, invoke, clone, state._function_code(unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_c_7633315c7b), (state, ))
                                            value_146 = _roots.keep(value_145())
                                            value_147 = _Cell(value_146)
                                            _stmt_stack[-1].append(value_147)
                                            value_148 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_140, value_141, value_142, value_143, value_144, value_147)
                                            _stmt_stack[-1].append(value_148)
                                            value_149 = _Cell(value_148)
                                            _stmt_stack[-1].append(value_149)
                                            value_150 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_138, value_139, value_149)
                                        value_151 = local_t2p_l604_5c73495b6a_128
                                        value_152 = value_151
                                    value_153 = _Cell(value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_126, value_127, value_153)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_155 = local_t2p_l600_fe6a3b0fe8_33
                                value_156 = value_155
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = _roots.keep(_Vector([value_32, value_157], 2))
                            local_t2p_l605_f3210bc4db_158 = _roots.bind(_Cell(value_158))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_160 = _roots.keep(local_t2p_l605_f3210bc4db_158)
                        value_161 = value_160
                    value_162 = _Cell(value_161)
                    _stmt_stack[-1].append(value_162)
                    value_163 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_162)
                    _stmt_stack[-1].append(value_163)
                    value_164 = value_163
                _roots.operands[0].append(value_164)
                return value_164
            except (_Return, _Thrown) as _stmt_error:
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
                value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_165)
                return value_165
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_e_834b204a06 = False
def fn_packages_client_store_lib_index_js_t2p_e_834b204a06(state):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_e_834b204a06"
    global _linked_fn_packages_client_store_lib_index_js_t2p_e_834b204a06, unit_530bf66cb1b8, unit_8bbb157562b1
    if not _linked_fn_packages_client_store_lib_index_js_t2p_e_834b204a06:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_c as unit_530bf66cb1b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_store_lib_index_js_t2p_e_834b204a06 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("packages_client_store_lib_index_js:936")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("notifySubscribers")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function notifySubscribers(listeners, label, ...args) {\n\tfor (const listener of [...listeners]) try {\n\t\tlistener(...args);\n\t} catch (error) {\n\t\tconsole.error(`${label} subscriber failed:`, error);\n\t}\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_530bf66cb1b8.fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_530bf66cb1b8.fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8, invoke, clone, state._function_code(unit_530bf66cb1b8.fn_packages_client_store_lib_index_js_t2p_c_67c535b7f8), (state, ))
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

_linked_fn_packages_client_store_lib_index_js_t2p_e_059369cee1 = False
def fn_packages_client_store_lib_index_js_t2p_e_059369cee1(state):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_e_059369cee1"
    global _linked_fn_packages_client_store_lib_index_js_t2p_e_059369cee1, unit_150b0a3505e0
    if not _linked_fn_packages_client_store_lib_index_js_t2p_e_059369cee1:
        from harness._translated.units.packages.client.store.lib import index_80d77dc70a as unit_150b0a3505e0
        _linked_fn_packages_client_store_lib_index_js_t2p_e_059369cee1 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_store_lib_index_js____ds_7889e99493.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
