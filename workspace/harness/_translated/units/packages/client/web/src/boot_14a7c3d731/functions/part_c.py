# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_ts_t2p_modu_784578a68c = False
def fn_packages_client_web_src_boot_ts_t2p_modu_784578a68c(state):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_modu_784578a68c"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_modu_784578a68c, unit_b302c8ce0eaa
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_modu_784578a68c:
        from harness._translated.units.packages.client.web.src import boot_client_bc70d6baf0 as unit_b302c8ce0eaa
        _linked_fn_packages_client_web_src_boot_ts_t2p_modu_784578a68c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_web_src_boot_client_ts_t_32a2918cad.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_541f89e958 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_541f89e958(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_541f89e958"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_541f89e958, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_541f89e958:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_541f89e958 = True
    with state._heap.frame(state, (local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l9_48b1474cb7_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_b8d7d70265 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_b8d7d70265(state, local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_b8d7d70265"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_b8d7d70265, unit_4dbcdaf8949f, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_b8d7d70265:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_a as unit_4dbcdaf8949f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_b8d7d70265 = True
    with state._heap.frame(state, (local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l137_81d478ef98_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l136_ae846fa7aa_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_4dbcdaf8949f.fn_packages_client_web_src_boot_ts_t2p_asyn_43d55e42e3(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_4dbcdaf8949f.fn_packages_client_web_src_boot_ts_t2p_asyn_43d55e42e3, invoke, clone, state._function_code(unit_4dbcdaf8949f.fn_packages_client_web_src_boot_ts_t2p_asyn_43d55e42e3), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_0efef1d3a1 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_0efef1d3a1(state, local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_0efef1d3a1"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_0efef1d3a1, unit_a28d0c353178, unit_b90ca878708d
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_0efef1d3a1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_f as unit_b90ca878708d
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_0efef1d3a1 = True
    with state._heap.frame(state, (local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l143_6d81c35155_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("moduleLoader_2797")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l143_6d81c35155_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l143_6d81c35155_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l142_7614050236_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_4a4c7325b5(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_4a4c7325b5, invoke, clone, state._function_code(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_4a4c7325b5), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a0952196c4 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_a0952196c4(state, local_t2p_l146_e0c98ecf34_0, local_t2p_l147_f90dc91665_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_a0952196c4"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a0952196c4, unit_a28d0c353178, unit_b90ca878708d
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a0952196c4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_f as unit_b90ca878708d
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a0952196c4 = True
    with state._heap.frame(state, (local_t2p_l146_e0c98ecf34_0, local_t2p_l147_f90dc91665_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l147_f90dc91665_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("win_2755")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l147_f90dc91665_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l147_f90dc91665_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l146_e0c98ecf34_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_27d8fbfb7a(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_27d8fbfb7a, invoke, clone, state._function_code(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_27d8fbfb7a), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5c3a7f884c = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_5c3a7f884c(state, local_t2p_l290_3751000242_0, local_t2p_l291_5809a249c8_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_5c3a7f884c"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5c3a7f884c, unit_4312bb1193ed, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_f5c43983ab44, unit_ff604e797b52
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5c3a7f884c:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_9 as unit_4312bb1193ed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_d as unit_f5c43983ab44
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_7 as unit_ff604e797b52
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5c3a7f884c = True
    with state._heap.frame(state, (local_t2p_l290_3751000242_0, local_t2p_l291_5809a249c8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l291_5809a249c8_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("Promise")
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(True)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l292_88a9b18506_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l292_88a9b18506_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l292_88a9b18506_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "all"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l293_f687b2b006_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l293_f687b2b006_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l292_88a9b18506_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l293_f687b2b006_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l294_45012bf809_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l294_45012bf809_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l294_45012bf809_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l292_88a9b18506_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l293_f687b2b006_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_28 = local_t2p_l291_5809a249c8_1.get()
                                            _stmt_stack[-1].append(value_28)
                                            value_29 = _Cell(value_28)
                                            _stmt_stack[-1].append(value_29)
                                            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_29)
                                            _stmt_stack[-1].append(value_30)
                                            value_31 = _Cell(value_30)
                                            _stmt_stack[-1].append(value_31)
                                            value_32 = _Cell("manifest")
                                            _stmt_stack[-1].append(value_32)
                                            value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                                            _stmt_stack[-1].append(value_33)
                                            value_34 = _Cell(value_33)
                                            _stmt_stack[-1].append(value_34)
                                            value_35 = _Cell("plugins")
                                            _stmt_stack[-1].append(value_35)
                                            value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                                            _stmt_stack[-1].append(value_36)
                                            local_t2p_l295_2000fa4f39_36 = value_36
                                            _roots.scopes[-1].append(local_t2p_l295_2000fa4f39_36)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_38 = local_t2p_l295_2000fa4f39_36
                                            value_39 = _Cell(value_38)
                                            _stmt_stack[-1].append(value_39)
                                            value_40 = "filter"
                                            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = _Cell(value_41)
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_39, value_42)
                                            _stmt_stack[-1].append(value_43)
                                            local_t2p_l296_e9b6d1fa5b_43 = value_43
                                            _roots.scopes[-1].append(local_t2p_l296_e9b6d1fa5b_43)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_45 = local_t2p_l295_2000fa4f39_36
                                            value_46 = _Cell(value_45)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = local_t2p_l296_e9b6d1fa5b_43
                                            value_48 = _Cell(value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_46, value_48)
                                            _stmt_stack[-1].append(value_49)
                                            local_t2p_l297_2848b409cc_49 = value_49
                                            _roots.scopes[-1].append(local_t2p_l297_2848b409cc_49)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_51 = local_t2p_l297_2848b409cc_49
                                        value_52 = _Cell(value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = local_t2p_l295_2000fa4f39_36
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = local_t2p_l296_e9b6d1fa5b_43
                                        value_56 = _Cell(value_55)
                                        _stmt_stack[-1].append(value_56)
                                        def value_57():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_58 = _Cell("")
                                                    _stmt_stack[-1].append(value_58)
                                                    value_59 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = _Cell("")
                                                    _stmt_stack[-1].append(value_60)
                                                    value_61 = _Cell(False)
                                                    _stmt_stack[-1].append(value_61)
                                                    value_62 = _Cell(True)
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = local_t2p_l290_3751000242_0.get()
                                                    _stmt_stack[-1].append(value_63)
                                                    value_64 = _Cell(value_63)
                                                    _stmt_stack[-1].append(value_64)
                                                    def value_65(capture0):
                                                        def invoke(argument1, argument2, argument3, argument4):
                                                            return unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_call_9680df8c91(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                        def clone():
                                                            value_66 = capture0.get()
                                                            value_67 = _Cell(value_66)
                                                            return value_65(value_67)
                                                        return _Function(unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_call_9680df8c91, invoke, clone, state._function_code(unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_call_9680df8c91), (state, capture0,))
                                                    value_68 = _roots.keep(value_65(value_64))
                                                    value_69 = _Cell(value_68)
                                                    _stmt_stack[-1].append(value_69)
                                                    value_70 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_58, value_59, value_60, value_61, value_62, value_69)
                                                    _stmt_stack[-1].append(value_70)
                                                    value_71 = _Cell(value_70)
                                                    _stmt_stack[-1].append(value_71)
                                                    value_72 = _roots.keep(_Vector([value_71], 1))
                                                    local_t2p_l298_485020c907_72 = _roots.bind(_Cell(value_72))
                                                value_74 = _roots.keep(local_t2p_l298_485020c907_72)
                                                value_75 = value_74
                                            return value_75
                                        value_76 = _roots.keep(value_57())
                                        value_77 = _Cell(value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_52, value_54, value_56, value_77)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = value_78
                                    local_t2p_l299_75376850f1_79 = value_79
                                    _roots.scopes[-1].append(local_t2p_l299_75376850f1_79)
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l299_75376850f1_79
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = "map"
                                    value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_82, value_85)
                                    _stmt_stack[-1].append(value_86)
                                    local_t2p_l300_5837fcac6d_86 = value_86
                                    _roots.scopes[-1].append(local_t2p_l300_5837fcac6d_86)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_88 = local_t2p_l299_75376850f1_79
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = local_t2p_l300_5837fcac6d_86
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_89, value_91)
                                    _stmt_stack[-1].append(value_92)
                                    local_t2p_l301_ffbfeb1fe0_92 = value_92
                                    _roots.scopes[-1].append(local_t2p_l301_ffbfeb1fe0_92)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_94 = local_t2p_l301_ffbfeb1fe0_92
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = local_t2p_l299_75376850f1_79
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = local_t2p_l300_5837fcac6d_86
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_100 = _Cell("")
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = _Cell("")
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = _Cell(False)
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = _Cell(True)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = local_t2p_l290_3751000242_0.get()
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = _Cell(value_105)
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = local_t2p_l291_5809a249c8_1.get()
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = _Cell(value_107)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = _Cell("modules_5632")
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_108, value_109)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = _Cell(value_110)
                                        _stmt_stack[-1].append(value_111)
                                        def value_112(capture0, capture1):
                                            def invoke(argument2, argument3, argument4, argument5):
                                                return unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_call_447b331ed1(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                            def clone():
                                                value_113 = capture0.get()
                                                value_114 = _Cell(value_113)
                                                value_115 = capture1.get()
                                                value_116 = _Cell(value_115)
                                                return value_112(value_114, value_116)
                                            return _Function(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_call_447b331ed1, invoke, clone, state._function_code(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_call_447b331ed1), (state, capture0, capture1,))
                                        value_117 = _roots.keep(value_112(value_106, value_111))
                                        value_118 = _Cell(value_117)
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_100, value_101, value_102, value_103, value_104, value_118)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = _Cell(value_119)
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = _roots.keep(_Vector([value_120], 1))
                                        local_t2p_l302_10e8864d93_121 = _roots.bind(_Cell(value_121))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_123 = _roots.keep(local_t2p_l302_10e8864d93_121)
                                    value_124 = value_123
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_95, value_97, value_99, value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = value_126
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = _roots.keep(_Vector([value_128], 1))
                            local_t2p_l303_3e82642130_129 = _roots.bind(_Cell(value_129))
                        value_131 = _roots.keep(local_t2p_l303_3e82642130_129)
                        value_132 = value_131
                    value_133 = _Cell(value_132)
                    _stmt_stack[-1].append(value_133)
                    value_134 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_133)
                    _stmt_stack[-1].append(value_134)
                    value_135 = value_134
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_136)
            _stmt_stack.append([])
            try:
                value_138 = local_t2p_l291_5809a249c8_1.get()
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = local_t2p_l290_3751000242_0.get()
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                def value_142(capture0):
                    def invoke(argument1):
                        return unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_6ea06b70ac(state, capture0, _Cell(argument1))
                    def clone():
                        value_143 = capture0.get()
                        value_144 = _Cell(value_143)
                        return value_142(value_144)
                    return _Function(unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_6ea06b70ac, invoke, clone, state._function_code(unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_6ea06b70ac), (state, capture0,))
                value_145 = _roots.keep(value_142(value_141))
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_139, value_146)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_web_src_boot_ts_t2p_expo_1672d4f6b4 = False
def fn_packages_client_web_src_boot_ts_t2p_expo_1672d4f6b4(state):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_expo_1672d4f6b4"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_expo_1672d4f6b4, unit_d92e9b45c96d
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_expo_1672d4f6b4:
        from harness._translated.units.packages.client.web.src import boot_14a7c3d731 as unit_d92e9b45c96d
        _linked_fn_packages_client_web_src_boot_ts_t2p_expo_1672d4f6b4 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_web_src_boot_ts_AppWebEn_b559bfdf3b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
